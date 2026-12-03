#include "index_math.h"

constexpr uint8_t STEP_PIN = 2;
constexpr uint8_t DIRECTION_PIN = 3;
constexpr uint8_t DRIVER_ENABLE_PIN = 4;
constexpr uint8_t HOME_PIN = 5;
constexpr uint8_t LIGHT_ENABLE_PIN = 9;

constexpr uint32_t MOTOR_STEPS_PER_TURN = 200;
constexpr uint32_t MICROSTEPS = 16;
constexpr uint32_t MOTOR_TURNS_NUMERATOR = 3;
constexpr uint32_t MOTOR_TURNS_DENOMINATOR = 2;
constexpr uint32_t STEPS_PER_TURN =
    MOTOR_STEPS_PER_TURN * MICROSTEPS * MOTOR_TURNS_NUMERATOR /
    MOTOR_TURNS_DENOMINATOR;
constexpr uint32_t HOME_TO_JARED_STEPS = 0;  // Adjust after aligning the lamp.
constexpr uint8_t CLOCKWISE_LEVEL = HIGH;   // Verify with the sculpture removed.
constexpr uint8_t HOME_ACTIVE = LOW;        // Normally open switch to GND.
constexpr bool KEEP_LIGHT_ON_DURING_TRAVEL = false;
constexpr uint16_t REVEAL_MILLISECONDS = 3600;
constexpr uint16_t SETTLE_MILLISECONDS = 300;
constexpr uint16_t TRAVEL_MICROSECONDS = 2500000UL / positionForStop(STEPS_PER_TURN, 1);
constexpr uint16_t HOME_MICROSECONDS = TRAVEL_MICROSECONDS * 2;
constexpr uint16_t HOME_CREEP_MICROSECONDS = TRAVEL_MICROSECONDS * 4;
constexpr uint32_t REHOME_AFTER_CYCLES = 6;

static_assert(STEPS_PER_TURN >= 200, "Invalid motor/drive ratio");
static_assert(HOME_TO_JARED_STEPS < STEPS_PER_TURN, "Home offset must be less than one turn");
static_assert(HOME_CREEP_MICROSECONDS <= 16000, "Home pulse exceeds the Arduino delay range");

bool homeMatches(bool active) {
  for (uint8_t sample = 0; sample < 3; ++sample) {
    if ((digitalRead(HOME_PIN) == HOME_ACTIVE) != active) return false;
    if (sample < 2) delayMicroseconds(450);
  }
  return true;
}

void direction(bool clockwise) {
  digitalWrite(DIRECTION_PIN, clockwise ? CLOCKWISE_LEVEL : !CLOCKWISE_LEVEL);
  delayMicroseconds(10);
}

void pulse(uint16_t period) {
  digitalWrite(STEP_PIN, HIGH);
  delayMicroseconds(4);
  digitalWrite(STEP_PIN, LOW);
  while (period > 16000) {
    delayMicroseconds(16000);
    period -= 16000;
  }
  delayMicroseconds(period > 4 ? period - 4 : 1);
}

bool seekSwitch(bool active, bool clockwise, uint32_t limit, uint16_t period) {
  direction(clockwise);
  for (uint32_t step = 0; step <= limit; ++step) {
    if (homeMatches(active)) return true;
    if (step < limit) pulse(period);
  }
  return false;
}

void moveSteps(uint32_t count) {
  direction(true);
  const uint32_t rampLimit = STEPS_PER_TURN / 24;
  const uint32_t ramp = count / 2 < rampLimit ? count / 2 : rampLimit;
  for (uint32_t i = 0; i < count; ++i) {
    uint32_t edge = i < count - 1 - i ? i : count - 1 - i;
    if (edge > ramp) edge = ramp;
    const uint32_t extra = ramp ? 2UL * TRAVEL_MICROSECONDS * (ramp - edge) / ramp : 0;
    pulse(TRAVEL_MICROSECONDS + extra);
  }
}

void fault() {
  digitalWrite(LIGHT_ENABLE_PIN, LOW);
  digitalWrite(DRIVER_ENABLE_PIN, HIGH);
  for (;;) {
    digitalWrite(LED_BUILTIN, HIGH);
    delay(160);
    digitalWrite(LED_BUILTIN, LOW);
    delay(300);
  }
}

void home() {
  digitalWrite(LIGHT_ENABLE_PIN, LOW);
  digitalWrite(DRIVER_ENABLE_PIN, LOW);
  const uint32_t backoffLimit = STEPS_PER_TURN / 8;
  if (!seekSwitch(false, false, backoffLimit, HOME_MICROSECONDS)) fault();
  if (!seekSwitch(true, true, STEPS_PER_TURN + backoffLimit, HOME_MICROSECONDS)) fault();
  if (!seekSwitch(false, false, backoffLimit, HOME_CREEP_MICROSECONDS)) fault();
  direction(false);
  for (uint32_t step = 0; step < STEPS_PER_TURN / 180; ++step) pulse(HOME_CREEP_MICROSECONDS);
  if (!seekSwitch(true, true, backoffLimit, HOME_CREEP_MICROSECONDS)) fault();
  moveSteps(HOME_TO_JARED_STEPS);
}

void reveal() {
  delay(SETTLE_MILLISECONDS);
  digitalWrite(LIGHT_ENABLE_PIN, HIGH);
  delay(REVEAL_MILLISECONDS);
  if (!KEEP_LIGHT_ON_DURING_TRAVEL) digitalWrite(LIGHT_ENABLE_PIN, LOW);
}

void setup() {
  digitalWrite(DRIVER_ENABLE_PIN, HIGH);
  pinMode(DRIVER_ENABLE_PIN, OUTPUT);
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIRECTION_PIN, OUTPUT);
  pinMode(HOME_PIN, INPUT_PULLUP);
  pinMode(LIGHT_ENABLE_PIN, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
  home();
}

void loop() {
  static uint32_t cycles = 0;
  reveal();
  for (uint8_t stop = 1; stop <= 3; ++stop) {
    moveSteps(positionForStop(STEPS_PER_TURN, stop) - positionForStop(STEPS_PER_TURN, stop - 1));
    if (stop < 3) reveal();
  }
  if (++cycles >= REHOME_AFTER_CYCLES) {
    home();
    cycles = 0;
  }
}

#ifndef JV_INDEX_MATH_H
#define JV_INDEX_MATH_H

#include <stdint.h>

// Compute every position from the datum so rounding does not accumulate.
constexpr uint32_t positionForStop(uint32_t stepsPerTurn, uint8_t stop) {
  return (stepsPerTurn * stop + 1) / 3;
}

#endif

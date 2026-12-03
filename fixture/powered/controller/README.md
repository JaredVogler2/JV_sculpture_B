# Automatic three-stop rotation

The mechanical drive uses a **1.8° NEMA17**, a **16-tooth motor pulley**, a **24-tooth spindle pulley**, and a **normally open mechanical home switch**. At 16× microstepping, each 120° clockwise move takes exactly **1,600 step pulses**. The fixed LED can stay lit between stops or illuminate each settled reveal.

Use an Arduino Uno or compatible 5 V controller and a STEP/DIR driver such as an A4988. The driver and LED power hardware are separate from the printed parts.

| Controller pin | Destination |
| --- | --- |
| D2 | Driver STEP |
| D3 | Driver DIR |
| D4 | Driver ENABLE, active low |
| D5 | Normally open home switch contact. Connect switch COM to controller GND. |
| D9 | Active-high control input of a compatible LED driver or its isolated control stage |
| GND | Driver logic/reference ground and the appropriate LED control reference |

Set the A4988 to 16× microstepping and set its current limit to the motor manufacturer's rating. Connect the two motor windings, regulated motor supply, fuse and local supply capacitor as specified for the driver module. Power the LED from its own matched current-limited driver and attach its metal heat sink. D9 is a control signal. If the LED driver has no compatible control input, leave D9 unconnected and switch the separate lamp on for the demonstration.

Open [shadow_indexer.ino](shadow_indexer/shadow_indexer.ino) with [index_math.h](shadow_indexer/index_math.h) in the same sketch directory. Select the Uno board and upload. With the sculpture removed, confirm that the spindle turns clockwise when seen looking toward the cup. If it turns the other way, flip `CLOCKWISE_LEVEL`. Check that the home flag actuates and releases the switch once per turn. The firmware turns off the controlled light and disables the motor if homing times out.

Align the cup's home mark with the JARED view. Set `HOME_TO_JARED_STEPS` for a small clockwise correction after the switch triggers. Then check VOGLER at +120° and the Boeing emblem at +240°. The default sequence holds each reveal for 3.6 seconds and rehomes after six full turns. Set `KEEP_LIGHT_ON_DURING_TRAVEL` to `true` to show intermediate shadows in the same beam.

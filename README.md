# Secure Communication Using Chaotic Signals

> **Status: work in progress.** The transmitter and masking stage work in simulation. The receiver does not yet synchronize or recover the message.

An analog study in Multisim of hiding a small message inside the signal of a Chua-type oscillator.

## The problem

Can a simple analog circuit hide a message in a noise-like carrier, and can a matching receiver remove that carrier again?

## Pipeline

```mermaid
flowchart LR
  M["Message: 50 mV, 1 kHz"] --> S["Summing amplifier"]
  T["Transmitter Chua oscillator"] --> S --> L["Masked signal"] --> D["Difference amplifier"] --> F["RC low-pass filter"] --> O["Output"]
  R["Receiver Chua oscillator"] --> D
  L -. "missing: synchronizing connection" .-> R
```

Each oscillator uses 8.2 mH, 56 nF, 4.7 nF, 1N4148 diodes and an op-amp.

## Current findings

Netlist taken from `working final.ms14` and simulated in ngspice with an idealized op-amp:

| Case | Transmitter/receiver correlation | Output/message correlation |
|---|---:|---:|
| Every part identical | 1.000 | 0.361 |
| One receiver capacitor 1 % larger | -0.037 | 0.495 |

![Simulated waveforms](results/ngspice_waveforms.png)

- The masking stage works: the line carries the inverted sum of message and carrier.
- No connection carries the transmitted signal into the receiver oscillator. The two match only when all parts are identical.
- The inverted line signal reaches the subtractor with the wrong sign, so the carrier is not cancelled.

## Next steps

1. Couple the received signal into the receiver oscillator.
2. Correct the sign at the subtractor.
3. Repeat the test with 1 % and 5 % component mismatch, and confirm in Multisim.

## Files

| Path | Contents |
|---|---|
| [working final.ms14](multisim/working%20final.ms14) | Latest transmitter and receiver circuit, for Multisim 14 |
| [multisim](multisim) | Earlier versions, from a single Chua oscillator onwards |
| [simulation](simulation) | ngspice decks for the three test cases, and the analysis script |
| [results](results) | Waveforms and measured correlations |

## Run it

```bash
cd simulation
ngspice -b identical.cir
ngspice -b mismatch1pct.cir
python analyse.py identical mismatch1pct
```

The Python script needs `numpy`.

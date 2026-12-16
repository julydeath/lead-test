# Lead test — research notes

_Extracted from the 13 Dec 2026 build brief._

## Lead test: how it works

The reader plates lead out of a treated blood drop onto a printed strip, then pulls it off again and measures the current. Chemists call this anodic stripping voltammetry.

1. A fingerprick gives two drops of blood, 50 µL ([LeadCare product sheet](https://mms.mckesson.com/product/802982/Magellan-Diagnostics-6253702)).
2. The blood is mixed with dilute hydrochloric acid. Most lead rides inside red cells, and the acid releases it ([FDA summary](https://510k.innolitics.com/device/K052549)).
3. A drop of the mix goes on a disposable strip with three printed electrodes.
4. The reader holds the strip at a negative voltage, so dissolved lead collects on it as metal ([CDC article](https://stacks.cdc.gov/view/cdc/199118/cdc_199118_DS1.pdf)).
5. The reader then sweeps the voltage upward. The lead comes off again and gives a current peak (CDC article).
6. A calibration curve turns the size of that peak into µg/dL.

**Two designs to learn from**

|  | LeadCare II, on sale | University of Maryland prototype, 2026 |
| --- | --- | --- |
| Strip | Gold particles in an inert layer | Plain carbon strip; bismuth is added through the acid |
| Sample step | One reagent tube | 50 µL blood into 75 µL of 1.8 M acid, 10 minutes, then a 5 µm filter |
| Time to result | 3 minutes | About 20 minutes |
| Tested on | Human blood | Nine animal reference samples; no human blood yet |
| Source | [Maker's instructions](https://www.vitalitymedical.com/pub/pdf/instructions-for-leadcare-analyzer-firmware-1.09.pdf) | [Biosensors paper](https://www.mdpi.com/2079-6374/16/7/393) |

**The number to hit.** The US reference level is 3.5 µg/dL, which is 35 µg/L of blood. After the prototype's dilution that becomes 14 µg/L on the strip (my arithmetic). The bench target is therefore a clean, repeatable peak near 10 µg/L.

**Settings to start from.** The prototype plates at −1.0 V, then sweeps from −0.7 V to −0.2 V with a 20 Hz square wave (Biosensors paper).

**How good the prototype is.** Its detection limit was 1.44 µg/dL. Errors against lab values ran from 0.55% to 34%, and were 10.9% at the reference level (Biosensors paper).

**Why this is hard.** The market leader's system drew the most serious class of US recall over inaccurate results ([Hokkaido study](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/89538/CHEM79109%20Revised%20Manuscript_changes%20accepte.pdf)). Accuracy at low levels is the whole product.

**Where the invention is.** The reader is the easy part. The Maryland team traced its scatter to droplet size and filtrate volume, so the prize is a strip and cartridge an untrained health worker cannot get wrong.

## Lead test: parts and tools for a bench prototype

Start on a host lab's instrument and buy almost nothing until a lead peak shows.

| Part | Job | A starting option |
| --- | --- | --- |
| Potentiostat | Sets the voltage and reads the tiny current | Borrow the host lab's first. The Maryland team used a PalmSens EmStat3 and says a suitable low-cost unit runs about $200 ([Biosensors paper](https://www.mdpi.com/2079-6374/16/7/393)) |
| Own reader, later | The product's electronics | A board around the AD5941 chip. The open HunStat2 design uses it and costs about $30 to build ([Analytical Methods, 2025](https://pubs.rsc.org/en/content/articlehtml/2025/ay/d5ay01179e)) |
| Strips | Where the lead plates | The carbon strip from Zimmer & Peacock named in the Maryland paper |
| Chemicals | Free the lead and help it plate | Hydrochloric acid, bismuth, lead standard and acetate buffer, bought and stored by the host lab |
| Lab tools | Handle small volumes | Micropipettes, 5 µm filters, gloves, a fume hood |
| Reference check | Proves accuracy | NIST goat-blood standard in four levels, 0.4–45 µg/dL ([NIST](https://www.nist.gov/node/1195811)), and a lab mass-spectrometry result |
| Software | Turns a curve into a number | Python for baseline removal, peak finding and calibration; a phone app later |

- **Do not buy first:** the PalmSens development kit. It lists at £1,458 before tax ([Digi-Key](https://www.digikey.co.uk/en/products/detail/palmsens-bv/ESPICO-DK/12817919)).
- **An older open reader:** CheapStat cost under $80 and already supported stripping voltammetry ([PLOS ONE, 2011](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3172209/)).
- **What the team has:** firmware, app and data skills, which cover the reader.
- **What it lacks:** wet chemistry and a lab with a fume hood and waste disposal. That is the electrochemist's side.

## Lead test: papers and videos

The Maryland paper is the blueprint; read it before anything else.

**Papers**

- [Warren and others, 2026](https://www.mdpi.com/2079-6374/16/7/393): the full fingerprick-to-result method on a cheap carbon strip. Its supporting files include a video of the system running.
- [LeadCare II FDA summary](https://510k.innolitics.com/device/K052549): how the commercial system is built.
- [HunStat2, 2025](https://pubs.rsc.org/en/content/articlehtml/2025/ay/d5ay01179e): an open $30 potentiostat built on the AD5941 chip.
- [CheapStat, 2011](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3172209/): an early open potentiostat that already ran stripping voltammetry.
- [Bullen and others, 2022](https://doi.org/10.1371/journal.pone.0262124): an open potentiostat measuring arsenic in Mexican groundwater by the same stripping method.
- [NIST blood standard](https://www.nist.gov/node/1195811): the reference material labs use to check blood-lead accuracy.

**Videos**

- [LeadCare II training](https://www.youtube.com/watch?v=TIpn8d0fKFA): the commercial test, start to finish.
- [Stripping voltammetry on printed strips](https://www.youtube.com/watch?v=DaCVh6_Xx8U): a bench demo from the strip maker.
- [Stripping voltammetry pre-lab lecture](https://www.youtube.com/watch?v=Zk6gw0xq7jQ): the theory, using cadmium and lead.
- [Choosing a printed electrode](https://www.youtube.com/watch?v=_z_LSVlnKr0): what the strip types are.
- [Fingerstick collection for lead testing](https://www.youtube.com/watch?v=q31JWOnxrug): how the sample is taken.

The videos were chosen from their titles and descriptions; I cannot watch video.

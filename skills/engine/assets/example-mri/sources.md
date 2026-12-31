# MRI magnet Short: sources and checks
Read on 24 December 2026.

Hooks considered: (1) MRI ki BIJLI kaat do... phir bhi iska CHUMBAK band nahi hota! KYUN? [chosen: true, and the first frame proves it] (2) MRI mein kuch ghoomta nahi... phir itna shor KYUN? (3) Aapse ek baalisht door -269 degree... phir aap jamte KYUN nahi?
Answer in one sentence: the current runs in a closed loop of superconducting wire with no resistance, so once started it keeps flowing and keeps making the field without a power supply, as long as the wire stays cold.

## Numbers spoken or shown
- **Magnet is always on.** UK MHRA MRI safety guidelines v5 (2026), section 2.1: in superconducting systems the static field is always present. https://assets.publishing.service.gov.uk/media/6abcc48b386b60b8c599ea05/MHRA_MRI_Guidance_v5-0-04.pdf
- **Power supply is removed after ramp-up; current goes on in the loop; typical 500-1000 A.** https://mriquestions.com/how-to-ramp.html . Same in CERN school notes: supply off, leads detached, decay under 1e-8 per hour. https://arxiv.org/pdf/1501.07166
- **After a power cut:** magnets are insulated well enough to last several days to a week before they warm up enough to quench. https://mriquestions.com/what-is-a-quench.html . LIMIT: the cooling machine does need electricity, so "band nahi hota" is about the moment and days after the cut, not for ever. New low-helium magnets (0.7-7 litres) ride through a much shorter cut and may ramp themselves down.
- **About 5 tons:** MAGNETOM Aera 4.8 t, MAGNETOM Altea 4.2 t in operation (Siemens Healthineers product pages). Spoken "lagbhag".
- **30,000 times the Earth's field:** 1.5 T / 50 microtesla = 30,000. The Earth's field is 25-65 microtesla depending on place.
- **~64 MHz:** 42.577 MHz/T x 1.5 T = 63.9 MHz.
- **~90 kg on each metre of gradient wire:** F = I x B. 600 A (US patent 10,520,562) x 1.5 T = 900 N/m = 92 kgf; 625 A (MAGNETOM Avanto fit data sheet) gives 96 kgf. PEAK value, for wire running across the field. OWN SUM.
- **Noise:** over 100 dB in the bore, MHRA section 2.3.2; coil shaking from Lorentz forces: https://pmc.ncbi.nlm.nih.gov/articles/PMC9733908
- **~35 km of wire at 500 A:** 30 to 40 km for a whole-body 1.5 T magnet at 500 A, eight coils (six main, two shield), 2-3 MJ stored. https://pmc.ncbi.nlm.nih.gov/articles/PMC5472374/ (Its Table 4 gives 20-30 km, so this is an order of size, spoken as a round number.)
- **Same thin copper wire would melt in ~3 s:** Onderdonk's formula, 3 mm2 copper, 500 A, from 20 C to 1,083 C: 3.0 s. A 5 mm2 wire: 8 s. OWN SUM; the 3 mm2 size is our assumption, shown on screen.
- **-269 C:** liquid helium boils at 4.2 K. NbTi becomes superconducting below about 9.3 K. https://mriquestions.com/superconductive-design.html
- **~20 cm from you to the helium:** 90 cm magnet bore and 60-70 cm patient tunnel leave 10-15 cm each side, plus vacuum wall and shield about 5 cm (our estimate), plus the gap to the tunnel wall. "Ek baalisht" = a hand span. ESTIMATE.
- **Under 0.1% a year:** data-sheet stability is better than 0.1 ppm/hour; x 8,766 hours = 0.088% a year. OWN SUM. https://wiki.jlab.org/klproject/images/c/c8/MAGNETOM_Avanto-fit_data_sheet_E11C-min.pdf
- **750 times:** 1 litre of liquid helium becomes 757 litres of gas, Pace et al. 2019. https://nse.physics.unitn.it/docs/BiomedPhysEngExpress_5_2019_045021_Pace_etAl.pdf . 1,600 litres would make about 12 lakh litres.
- **Quench is the emergency way:** MHRA sections 4.4.3-4.4.6. Engineers can also ramp the field down slowly with a power supply, so the line says "TURANT" (at once).

## Shown, not to be copied
- Loose steel near a scanner kills: MHRA section 2.2.1 cites deaths from oxygen cylinders in 2001, 2018 and 2021. The film says "Khatarnaak: aisa kabhi na karein".

## Simplified in the pictures
- A scanner is wired to its supply, not plugged in with one plug. The plug stands for "power off". The scanner is a plain design of our own, not one maker's product.
- Hydrogen: at 1.5 T only a few more nuclei per million point along the field than against it. The arrows show the net effect.
- Field lines were calculated from the eight windings in the model; brightness, speed of the current and colours are ours. Coil shaking is exaggerated and labelled.
- Cutaway layers follow published radii where given; gaps between them are our estimate. The person in the cut view is a character model sliced flat, not real anatomy.
- The resistance curve is the right shape for NbTi (drop at 9.3 K) but not plotted from measured data.

## Sound
- Voice: ElevenLabs, Aaditya K, eleven_v4, one take, 755 credits (free plan: non-commercial, credit "elevenlabs.io" when published).
- Music: adapted from Antonio Vivaldi, "L'inverno" (Winter), RV 297, published 1725, public domain. The shivering quavers and chain of fifths were written down from knowledge of the piece and NOT compared note by note with a printed edition. No recording was copied.
- Instruments: VSCO 2 Community Edition samples, CC0 1.0. https://github.com/sgossner/VSCO-2-CE
- Sound effects: synthesised for this film (sfx.py).

## People
- Nurse and patient: Microsoft Rocketbox avatars (Medical_Female_01, Male_Adult_15) and three Rocketbox motion-capture clips. Copyright (c) 2020 Microsoft, MIT licence. https://github.com/microsoft/Microsoft-Rocketbox . They are digital characters, not real people. Arm, hand and patient poses were set by us.
- Room neon lights are a film choice; real MRI rooms are plainly lit.

---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 454
---

# Needle Stick Injury and Occupational Exposure

### Overview of Occupational Exposure

A `needle stick injury (NSI) or `occupational exposure occurs when `healthcare workers (HCWs) are accidentally exposed to [[blood]] or `body fluids through percutaneous injury (e.g., needle prick or cut with a sharp object) or mucocutaneous contact. This presents a significant risk for the transmission of `blood-borne pathogens (BBVs).

### Risk of Transmission

The risk of transmitting a viral infection following an accidental `needle stick injury` depends on the specific pathogen. The decreasing order of transmission risk is:
\*\*`Hepatitis B virus (HBV) > [[Hepatitis C|Hepatitis C virus]] (HCV) > [[Human immunodeficiency virus]] (HIV)\*\*

_Mnemonic:_ **B**igger **C**hance of **I**nfection (**B** > **C** > **I** for **B**e, **C**ee, **I**mmunodeficiency).

### Infectivity of Body Fluids

Not all body fluids pose the same risk following an `occupational exposure`.

| High-Risk / Potentially Infectious Fluids | Low-Risk Fluids (Unless visibly bloody) |
| :---------------------------------------- | :-------------------------------------- |
| `Blood`                                   | `Saliva                                 |
| `Semen and `vaginal secretions            | `Tears                                  |
| [[Cerebrospinal fluid]] (CSF)             | [[Sweat]]                               |
| `Synovial fluid                           | `Urine                                  |
| [[Pleural fluid]]                         | `Feces                                  |
| `Pericardial fluid                        | `Vomitus                                |
| [[Amniotic fluid]] and `Pus               | `Sputum                                 |

### Immediate Management and Sequence of Steps

When a `healthcare worker sustains a `needle stick injury`or`mucosal exposure, a specific sequence of actions must be immediately initiated to minimize the risk of `seroconversion.

> [!warning] Diagram Alert
> flowchart showing the sequence of steps following an accidental occupational exposure to blood or body fluids

1. **First Aid:** Immediately wash the exposed area thoroughly with soap and water. Do _not_ squeeze, suck, or rub the wound. For mucosal splashes (e.g., eyes), irrigate copiously with `normal saline or water.
2. **Report to Nodal Center:** Promptly report the incident to the [[hospital infection control committee]] or designated nodal center to track the report of the `source patient.
3. **First Dose of PEP:** Take the first dose of [[Measles containing vaccine#Post-Exposure Prophylaxis|Post-exposure prophylaxis]] (PEP) for `Human immunodeficiency virus` as soon as possible.
4. **Testing:** Draw blood for testing both the `source patient` and the exposed `healthcare worker` for `blood-borne viruses (HIV, HBV, HCV).
5. **Prophylactic Treatment:** Continue specific prophylactic treatment and monitoring for HIV and HBV based on the test results.

### Post-Exposure Prophylaxis (PEP) Protocols

#### 1. HIV Post-Exposure Prophylaxis

`Post-exposure prophylaxis` for HIV should be initiated ideally within 2 hours (and no later than 72 hours) following the exposure.

- **Duration:** The antiretroviral therapy (ART) regimen must be continued for **28 days**.
- **Preferred Regimen:** The standard [[Ritonavir|highly active antiretroviral therapy]] (HAART) used for PEP includes three drugs, typically \*\*[[Tenofovir]] + [[Lamivudine]] + [[Dolutegravir]]\*\*.

#### 2. HBV Post-Exposure Prophylaxis

The management of HBV exposure depends entirely on the previous vaccination status and the antibody titer (Anti-HBs) of the exposed `healthcare worker`.

| Vaccination Status of HCW   | Anti-HBs Titer              | Recommended Action                                                                               |
| :-------------------------- | :-------------------------- | :----------------------------------------------------------------------------------------------- |
| **Vaccinated**              | > 10 IU/mL (Protective)     | No treatment needed.                                                                             |
| **Vaccinated**              | < 10 IU/mL (Non-protective) | Administer `Hepatitis B immune globulin (HBIG) + single booster dose of [[Hepatitis B vaccine]]. |
| **Unvaccinated** or Unknown | Not applicable              | Administer `Hepatitis B immune globulin` (HBIG) + full 3-dose course of `Hepatitis B vaccine`.   |

#### 3. HCV Post-Exposure Prophylaxis

Currently, there is no `vaccine or specific `prophylactic drug available to prevent `Hepatitis C virus` infection after an exposure. Management relies on baseline testing and periodic monitoring of `HCV RNA and `liver enzymes to detect early infection, followed by appropriate antiviral treatment if the worker becomes infected.

### Prevention: Safe Handling and Disposal of Sharps

Adherence to [[Standard precautions]] is the most effective way to prevent a `needle stick injury`. Sharps management requires strict compliance with the following guidelines:

- **Avoid Unnecessary Use:** Minimize the use of `sharps whenever possible.
- **No Hand-to-Hand Passage:** Direct passing of [[Enucleation#Surgical Instruments|surgical instruments]] or `needles between personnel is contraindicated. Use a neutral "safe zone" or tray.
- **Never Recap Needles:** Do not recap, bend, or break `used needles by hand. If recapping is absolutely necessary, use a strictly one-handed scoop technique.
- **Never Leave Sharps Unattended:** Do not leave `sharps` on a trolley, bed, or bedside table.
- **Point-of-Use Disposal:** `Sharps` must be disposed of immediately into designated puncture-proof containers (typically White/Translucent colored bins in standard biomedical waste management) by the person who used them.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---

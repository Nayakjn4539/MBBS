---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1157
---

# Post Exposure Prophylaxis regimens for HIV Infection

### [[HIV  AIDS|Post Exposure Prophylaxis]] (PEP) for [[Human Immunodeficiency Virus]] (HIV)

Post Exposure Prophylaxis (PEP) is a short-term Antiretroviral Therapy (ART) administered to reduce the likelihood of acquiring Human Immunodeficiency Virus (HIV) infection after potential exposure, either occupationally or non-occupacionally. 

#### Indications and Risk Assessment
The primary indication for PEP in healthcare settings is Occupational Exposure to blood-borne pathogens via accidental percutaneous injuries (e.g., [[Needle Stick Injury]]), mucosal exposure, or exposure of non-intact skin to infected blood or body fluids. 

**Exposure Assessment:**
*   **Mild Exposure:** Mucous membrane/non-intact skin with small volumes.
*   **Severe Exposure:** Percutaneous injury with a solid/hollow needle, deep puncture, visible blood on device, or needle used in patient's artery/vein.

**Source Assessment:**
*   **Source HIV Negative:** PEP is not required.
*   **Source HIV Positive (Low Titre):** Asymptomatic, high Antiretroviral Drugs.
*   **Source HIV Positive (High Titre):** Advanced disease, symptomatic, low CD4 count, or acute seroconversion.
*   **Source Unknown:** Status cannot be determined; PEP decision is based on local epidemiology and exposure risk.

*Note: Due to the 21 to 28 days "window period" of HIV, an antibody-negative source might still be highly infectious if recently exposed. Thus, negative tests do not definitively rule out transmission risk in high-prevalence scenarios.*

> [!warning] Diagram Alert
> Flowchart detailing the risk assessment algorithm combining Exposure Codes and HIV Source Codes to determine the necessity of initiating PEP

#### Principles of PEP Administration
*   **Timing:** PEP must be initiated as soon as possible after the exposure. 
*   **Duration:** The standard duration for a complete PEP regimen is **28 days (4 weeks)**.
*   **Mechanism:** A combination of at least two, preferably three, antiretroviral drugs is given to maximally suppress viral replication, halting the integration of proviral DNA into the host cells and preventing permanent infection.

#### Standard PEP Regimens
According to the National AIDS Control Organization (NACO) and [[World Health Organization#World Health Organization|World Health Organization]] (WHO) guidelines, a 3-drug regimen is preferred to ensure maximum efficacy and prevent the emergence of drug-resistant mutants.

| Target Population | Preferred Regimen | Alternate Regimen (If preferred is unavailable/contraindicated) |
| :--- | :--- | :--- |
| **Adolescents and Adults** (>10 years of age and >30 kg weight) | **[[Tenofovir]]** (300 mg) + **[[Lamivudine]]** (300 mg) + **[[Dolutegravir]]** (50 mg) <br><br>*(FDC: One tablet OD)* | **Tenofovir** (300 mg) + **Lamivudine** (300 mg) + **[[Lopinavir]]** (200 mg)/ **[[Ritonavir]]** (50 mg) <br>*(Two tablets BD)* <br><br>**OR**<br><br>**Tenofovir** (300 mg) + **Lamivudine** (300 mg) + **[[Efavirenz]]** (600 mg) <br>*(FDC: One tablet OD)* |

*Other recognized WHO prophylactic alternatives include substituting Lamivudine with [[Emtricitabine]] (200 mg) and utilizing boosted protease inhibitors like [[Atazanavir]]/Ritonavir or integrase inhibitors like [[Raltegravir]].*

> **Mnemonic for Preferred PEP Regimen:** 
> Remember **"T-L-D saves the day!"** 
> **T** = **Tenofovir**
> **L** = **Lamivudine**
> **D** = **Dolutegravir**

#### Immediate Management and Follow-Up Protocols
1. **First Aid (Local Treatment):**
   *   Wash the exposed site thoroughly with soap and running water for at least 5 minutes.
   *   Mucous membranes (eyes, mouth) should be irrigated copiously with water or normal saline.
   *   *Contraindications:* Do NOT scrub the wound, suck the wound, or apply harsh antiseptics (like alcohol, iodine, or carbolic acid) directly into the wound as it may promote tissue damage and viral entry.
2. **Baseline Testing:** 
   *   Baseline rapid [[HIV  AIDS\|HIV testing]] should be offered to both the source and the exposed individual (with informed consent).
3. **Counselling:**
   *   Exposed individuals should receive counselling regarding the risk of transmission, drug toxicities, and the absolute necessity of strict adherence to the 28-day regimen.
   *   Advice on secondary transmission prevention (e.g., using condoms, avoiding blood donation) during the follow-up period.
4. **Other Pathogens:**
   *   Assess immune status against the Hepatitis B virus. If unvaccinated or non-immune, initiate the [[Hepatitis B vaccine]] series.
   *   No prophylaxis exists for [[Hepatitis C|Hepatitis C virus]], but baseline and follow-up testing is mandatory.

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

---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 183
---

### **Newer Drugs Introduced in ART under NACO**

Under the National AIDS Control Organization (NACO), Anti-Retroviral Therapy (ART) guidelines have undergone significant updates to include highly potent, less toxic, and high-genetic-barrier drugs. The major paradigm shift has been the introduction of **Integrase Strand Transfer Inhibitors (INSTIs)** and newer **Protease Inhibitors (PIs)**.

#### **1. Dolutegravir (DTG)**
Dolutegravir is an Integrase Strand Transfer Inhibitor (INSTI) that has revolutionized first-line HIV management in India. 

*   **Role in First-Line ART:** It is now the preferred third drug in the primary ART regimen for all People Living with HIV (PLHIV) aged >10 years and weighing >30 kg.
*   **The TLD Regimen:** NACO has transitioned to the **TLD** Fixed-Dose Combination (FDC) as a single daily pill. It comprises:
    *   <u>**T**</u>enofovir Disoproxil Fumarate (TDF 300 mg)
    *   <u>**L**</u>amivudine (3TC 300 mg)
    *   <u>**D**</u>olutegravir (DTG 50 mg).
*   **Pediatric Use:** DTG is also recommended as the preferred third drug for children older than 6 years and weighing more than 20 kg.
*   **Post-Exposure Prophylaxis (PEP):** Dolutegravir (50 mg OD) combined with Tenofovir/Lamivudine is now an approved and preferred PEP regimen for 28 days.
*   **Advantages:** High barrier to viral resistance, excellent virological suppression, and well-tolerated with minimal side effects compared to older drugs like Efavirenz. 

#### **2. Raltegravir (RAL)**
Raltegravir is another potent INSTI incorporated into the National program for specific indications.

*   **Role in Third-Line ART:** Introduced by NACO in 2015 for patients failing second-line ART regimens.
*   **Role in PEP:** Raltegravir (400 mg BD) plus Tenofovir/Emtricitabine is a preferred PEP regimen for healthcare workers exposed to HIV.
*   **Pregnancy:** Considered an acceptable alternative in patients who intend to become pregnant or initiate therapy during the first trimester.

#### **3. Darunavir (DRV)**
Darunavir is a newer, highly effective Protease Inhibitor (PI).

*   **Role in Third-Line ART:** Darunavir, boosted with Ritonavir (DRV/r), is the cornerstone of third-line ART provided at Centers of Excellence (CoE) and ART-Plus centers for patients failing second-line therapy.

---

### **Summary Table of Newer NACO ART Drugs**

| **Drug Name** | **Class** | **Current Role in NACO Guidelines** | **Key Advantage** |
| :--- | :--- | :--- | :--- |
| **Dolutegravir (DTG)** | Integrase Inhibitor (INSTI) | Preferred 1st-line (TLD regimen) & preferred PEP | High barrier to resistance, single daily pill (FDC). |
| **Raltegravir (RAL)** | Integrase Inhibitor (INSTI) | 3rd-line ART & alternative PEP regimen | Rapid viral load reduction, safe in pregnancy. |
| **Darunavir (DRV)** | Protease Inhibitor (PI) | 3rd-line ART (with Ritonavir booster) | Highly effective against PI-resistant viral strains. |

---

### **Mnemonics to Remember**

**Mnemonic for the New 1st Line Regimen (TLD):**
👉 **"<u>T</u>he <u>L</u>atest <u>D</u>efense"** against HIV!
*   **T** = **T**enofovir
*   **L** = **L**amivudine
*   **D** = **D**olutegravir 

**Mnemonic for Newer ART Drugs under NACO:**
👉 **"<u>D</u>octors <u>R</u>eally <u>D</u>emand"** better drugs!
*   **D** = **D**olutegravir
*   **R** = **R**altegravir
*   **D** = **D**arunavir

---

### **Clinical Relevance**
*   **Weight Gain & Glucose Monitoring:** Patients started on Dolutegravir should be monitored for weight gain (monthly) and blood glucose levels (six-monthly). Appropriate physical activity must be advised.
*   **Tuberculosis Co-infection:** If a patient is on a Rifampicin-containing Anti-Tubercular Treatment (ATT) regimen, the dose of Dolutegravir must be temporarily doubled (an additional 50 mg dose provided 12 hours after the regular dose) because Rifampicin lowers the serum concentration of Dolutegravir. This extra dose is continued until 2 weeks after ATT completion.
*   **Adherence:** The availability of TLD as a single, once-a-day Fixed-Dose Combination (FDC) pill drastically reduces the "pill burden," facilitating much better long-term adherence.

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

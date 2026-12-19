---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1159
---

# ARV prophylaxis of Infant

### Infant ARV Prophylaxis

**Core Objective:** In addition to maternal ART, an HIV-exposed infant must receive prophylactic antiretroviral drugs to minimize the risk of [[HIV  AIDS|HIV transmission]] during the perinatal period and via breastfeeding. 

The duration and type of ARV prophylaxis depend on the maternal viral load prior to delivery and the time required to achieve viral suppression.

#### Risk Stratification and Regimen Selection

The choice between single and dual drug regimens is dictated by the transmission risk of the HIV-exposed infant:

*   **Low-Risk Infants:** 
    *   **Condition:** Mothers receiving adequate maternal ART with established viral suppression.
    *   **Regimen:** Single drug ARV prophylaxis. 
    *   **Drug of Choice:** Syrup [[HIV  AIDS\|Nevirapine]] (NVP) administered for **6 weeks** after delivery.
*   **High-Risk Infants:** 
    *   **Condition:** Mothers who are ART naive at the time of delivery, or who have not taken an adequate duration of ART to achieve optimal viral suppression in breast milk.
    *   **Regimen:** Dual ARV prophylaxis.
    *   **Drugs of Choice:** Syrup Nevirapine (NVP) + Syrup [[Zidovudine]] (AZT).
    *   **Duration:** Administered for **12 weeks** (especially if the mother has opted for breastfeeding).

> [!warning] Diagram Alert
> Flowchart depicting the risk stratification of HIV-exposed infants and the subsequent selection between single-drug (6 weeks) and dual-drug (12 weeks) ARV prophylaxis

#### Standard Dosage and Administration 

| Risk Category | Clinical Scenario | Preferred Regimen & Dosage | Duration |
| :--- | :--- | :--- | :--- |
| **Low Risk** | Mother on ART with low viral load. | **Nevirapine (NVP) syrup** | 6 weeks |
| **High Risk** | ART naive mother / Suboptimal viral suppression / Opted for breastfeeding. | **Syrup Nevirapine** (1.5 ml once a day) + **Syrup Zidovudine** (1.5 ml twice a day) | 12 weeks |

*Note: Dosages above are examples for a standard newborn. Actual volume must be adjusted strictly according to the infant's weight band.*

#### Alternative Management in Drug Unavailability
If standard prophylactic syrups (like Zidovudine and Lopinavir/ritonavir or NVP) are unavailable at the facility, an alternative must be provided to ensure no disruption in prophylaxis:
*   **Alternative Regimen:** Paediatric **ZLN FDC tablets** (Zidovudine + [[Lamivudine]] + Nevirapine Fixed Dose Combination).
*   **Administration:** Given twice a day as per the infant's weight band until 12 weeks of age.

> **Mnemonic to remember High-Risk Infant Prophylaxis:**
> **"High risk babies need an A-Z N-etwork"** 
> **A**-**Z** = **AZT** (Zidovudine)
> **N** = **NVP** (Nevirapine)

#### Impact of Maternal ART and Infant Feeding
*   **Maternal Pre-exposure Prophylaxis Effect:** Concomitant maternal ART (e.g., [[Tenofovir]] + Lamivudine + [[Efavirenz]]) significantly lowers maternal viral load. When these drugs cross the placenta and enter breast milk, they provide an effective form of [[Rabies#Pre-Exposure Prophylaxis|pre-exposure prophylaxis]] directly to the infant, preventing the replication of any transmitted virions.
*   **Breastfeeding Safety:** Thanks to concurrent maternal and infant ARV intervention, breastfeeding is rendered much safer. This combined strategy gives the HIV-exposed infant the highest probability of HIV-free survival while retaining the nutritional and immunological benefits of breast milk.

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

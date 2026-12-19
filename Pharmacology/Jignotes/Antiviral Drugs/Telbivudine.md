---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1106
---

# Telbivudine

### Class and Overview
Telbivudine is an orally active nucleoside analogue and an antiviral drug primarily indicated for the treatment of Hepatitis B virus (HBV) infection. Although it demonstrates superior antiviral efficacy compared to older agents like [[lamivudine]] and adefovir, its clinical utility is now severely limited and it is **not recommended as a first-line agent** due to a very high incidence of viral resistance.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of nucleoside analogues incorporating into viral DNA and causing chain termination in Hepatitis B virus replication

### Mechanism of Action
*   **Phosphorylation:** Like other nucleoside analogues, telbivudine must be phosphorylated by host cellular kinases to its active triphosphate form.
*   **Target:** It competitively inhibits the HBV DNA polymerase (which also has [[reverse transcriptase]] activity).
*   **Action:** Incorporation of the active triphosphate form into the growing viral DNA strand leads to **chain termination**, thereby halting viral replication.

### Pharmacokinetics (ADME)

| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Good oral absorption; bioavailability is approximately 68%. |
| **Food Effect** | Food intake does not significantly affect pharmacokinetics. |
| **Distribution** | Widely distributed into body tissues. |
| **Metabolism & Excretion** | Eliminated entirely as unchanged drug in the urine. |
| **Half-life ($t_{1/2}$)** | Long elimination half-life of 40 to 49 hours, allowing for once-daily dosing. |
| **Dose Adjustments** | Strictly required in patients with moderate-to-severe renal dysfunction and those undergoing hemodialysis. |

*Standard Dosage:* 600 mg orally once daily for patients $\ge$ 16 years of age. 

### Clinical Indications
*   **[[Hepatitis B|Chronic Hepatitis B]] (CHB):** Indicated for adult patients ($\ge$ 16 years) who have evidence of active viral replication combined with persistently elevated serum aminotransferases (alanine aminotransferase or aspartate aminotransferase) or histologically active disease.
*   **Current Status:** Due to the emergence of safer, highly potent alternatives with high genetic barriers to resistance (e.g., [[tenofovir]], [[entecavir]]), telbivudine is currently categorized as an alternative agent rather than a preferred drug.

### Adverse Effects
Telbivudine is generally well-tolerated, but it has specific, distinctive toxicities that require monitoring:
1.  **Musculoskeletal Toxicity:** The most significant and common adverse events leading to drug discontinuation include myalgia, [[Muscular Dystrophy|myopathy]], and significant elevations in [[creatine kinase]] (CK). Asymptomatic Grade 3 to 4 creatine kinase elevations are notably more common with telbivudine than with lamivudine after 2 years of therapy.
2.  **Gastrointestinal and Systemic:** Nausea, diarrhea, and marked fatigue.
3.  **Hepatitis flares:** Abrupt discontinuation of the drug can cause severe rebound flares of hepatitis.

### Drug Interactions & Contraindications
*   **[[Interferons|Interferon-alpha]] (IFN-$\alpha$):** Co-administration of telbivudine with IFN-$\alpha$ (including pegylated forms) significantly increases the risk of developing severe [[Inherited Peripheral Neuropathy|peripheral neuropathy]]. **This combination must be avoided**.

### Resistance & Treatment Failure
*   **High Resistance Rates:** Resistance to telbivudine emerges in approximately 22% of patients after 2 years of continuous treatment. 
*   **Clinical Consequence:** The development of viral resistance places the patient at an increased risk for hepatic decompensation.
*   **Cross-Resistance:** Hepatitis B virus strains that have developed resistance to lamivudine are typically **not** responsive to telbivudine.

### Mnemonic for Telbivudine Toxicities
> **"TEL-C"**
> **T**ingling/Neuropathy (when combined with Interferon)
> **E**nzyme elevation (**C**K - creatine kinase)
> **L**iver flares (upon withdrawal)
> **C**ross-resistance with lamivudine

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

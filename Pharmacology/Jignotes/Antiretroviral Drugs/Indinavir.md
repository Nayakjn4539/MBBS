---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1141
---

# Indinavir

### Classification and Clinical Use
**Indinavir** is a potent, first-generation antiretroviral agent belonging to the class of **[[Protease inhibitors]]** (PIs). It is utilized as a crucial component of **[[Ritonavir|highly active antiretroviral therapy]]** (HAART) for the treatment of **[[Human Immunodeficiency Virus]]** (HIV-1 and HIV-2) infections, usually given in combination with two **[[Nucleoside reverse transcriptase inhibitors]]** (NRTIs).

### Mechanism of Action
*   **Target Enzyme:** Indinavir specifically and competitively binds to the active site of the **HIV aspartyl protease** enzyme. 
*   **Action:** Normally, HIV protease cleaves the biologically inert viral polyproteins (**Gag-Pol polyprotein**) into essential structural and functional proteins (such as [[reverse transcriptase]], integrase, and core structural proteins).
*   **Result:** By inhibiting this cleavage, Indinavir arrests the late stage of the viral replication cycle (maturation). This results in the release of immature, non-infectious viral particles, thereby halting further rounds of cellular infection. 

> [!warning] Diagram Alert
> Flowchart demonstrating the cleavage of HIV polyproteins Gag and Gag-Pol by HIV protease, and the inhibition of this specific maturation step by Indinavir resulting in immature virions

### Pharmacokinetics 

| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption & Bioavailability** | Rapidly absorbed with oral bioavailability around 60–65%. <br> *Critical Note:* Bioavailability is significantly **decreased (up to 77%) by high-fat meals**. It must be taken on an empty stomach or with a light, low-fat meal. |
| **Protein Binding** | Approximately 60% bound to plasma proteins. |
| **Half-Life ($t_{1/2}$)** | Short half-life of roughly **1.8 hours**. Because of this, it demands frequent dosing unless combined with a boosting agent. |
| **Metabolism** | Extensively metabolized in the liver predominantly by the **[[cytochrome P450]]** system, specifically the **CYP3A4** isoenzyme. Does *not* autoinduce its own metabolism. |
| **Excretion** | Predominantly excreted in feces via biliary clearance. Only a small fraction (9–12%) is excreted unchanged in the urine. |

### Pharmacological "Boosting"
To overcome the short half-life and heavy pill burden, Indinavir is frequently co-administered with a sub-therapeutic dose of **Ritonavir**. 
*   **Mechanism:** Ritonavir is a potent inhibitor of **CYP3A4**.
*   **Clinical Benefit:** It reduces the first-pass metabolism and systemic clearance of Indinavir, effectively "boosting" its plasma concentration, increasing its half-life, and allowing for less frequent dosing and better patient compliance. 

### Adverse Effects
Protease inhibitors share class-specific side effects, but Indinavir is notable for its distinct renal and hepatic complications. 

1. **Renal Toxicity (Nephrolithiasis / [[Urolithiasis]]):**
   *   Indinavir has poor solubility and can precipitate out of solution, crystallizing in the urinary tract.
   *   *Management:* Patients must maintain high fluid intake (at least 1.5 to 2 liters of water daily) to prevent kidney stones.
2. **Metabolic Complications (PI Class Effects):**
   *   **Lipodystrophy syndrome**: Fat redistribution presenting as a "buffalo hump" (cervicodorsal fat pad), central/abdominal obesity, breast enlargement, and concurrent wasting of the limbs and face.
   *   **[[Hyperlipidemia|Dyslipidemia]]**: Elevated serum triglycerides and cholesterol. 
   *   **Insulin resistance**: Hyperglycemia and potential exacerbation or precipitation of [[Diabetes mellitus]]. 
3. **Hepatic/GI Effects:**
   *   **[[Hereditary Hyperbillirubinemia|Hyperbilirubinemia]]**: Indirect (unconjugated) hyperbilirubinemia without significant liver damage (similar to Gilbert syndrome) can occur due to inhibition of hepatic glucuronyl transferase.
   *   Gastrointestinal intolerance (nausea, vomiting, diarrhea).
4. **Neurological/General:**
   *   Asthenia, headache, dizziness.

> **Mnemonic for Indinavir Side Effects:**
> **"INDI-navir causes INDI-ana stones"**
> *   **I**nsulin resistance
> *   **N**ephrolithiasis (crystallizes in urine)
> *   **D**yslipidemia / **D**istribution of fat (Lipodystrophy)
> *   **I**ndirect hyperbilirubinemia

### Important Drug Interactions
Because Indinavir is both a substrate and an inhibitor of **CYP3A4**, it is prone to numerous clinically significant drug interactions.

| Drug Class / Example | Interaction Mechanism | Clinical Consequence |
| :--- | :--- | :--- |
| **Antimycobacterials** (e.g., [[Rifampin]]) | Potent induction of CYP3A4 | Dramatically accelerates the clearance of Indinavir, leading to subtherapeutic levels and virologic failure. **Contraindicated**. |
| **[[Ergot Alkaloids]]** / **[[Benzodiazepines]]** (e.g., [[Barbiturates and Benzodiazepines\|Midazolam]]) | Inhibition of CYP3A4 by Indinavir | Increases plasma levels of these drugs, risking severe toxicity (e.g., prolonged sedation, respiratory depression, ischemia). |
| **[[HMG-CoA Reductase Inhibitors\|Statins]]** (e.g., [[Simvastatin]], [[Lovastatin]]) | Inhibition of CYP3A4 by Indinavir | Markedly elevated statin levels increasing the risk of severe [[Muscular Dystrophy\|myopathy]] and **[[Rhabdomyolysis]]**. |
| **[[Proton Pump Inhibitors]]** / Antacids | Gastric pH alteration | May decrease the absorption of certain PIs; spacing of doses is frequently required. |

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

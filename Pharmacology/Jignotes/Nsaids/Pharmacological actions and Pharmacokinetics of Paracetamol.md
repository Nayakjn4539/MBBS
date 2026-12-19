---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 179
---

# Pharmacological actions and Pharmacokinetics of Paracetamol

### Pharmacological Actions of Paracetamol (Acetaminophen)

[[Paracetamol]] (also known as [[Acetaminophen]]) is an active metabolite of phenacetin and acts as a widely used analgesic and antipyretic agent. While often grouped with NSAIDs (Non-steroidal Anti-inflammatory Drugs), its pharmacological profile differs significantly from traditional members of this class.

*   **Analgesic and Antipyretic Actions**: Paracetamol raises the threshold to painful stimuli and reduces fever effectively. It achieves this by inhibiting the enzyme cyclooxygenase (COX) predominantly within the [[Central Nervous System]] (CNS), which prevents the synthesis of [[prostaglandins]] and other [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]] responsible for fever and pain.
*   **Anti-inflammatory Action**: Unlike typical NSAIDs, Paracetamol possesses very weak or poor anti-inflammatory activity. This is because its ability to inhibit cyclooxygenase is easily neutralized in the presence of cellular peroxides, which are found in high concentrations at the site of peripheral [[inflammation]].
*   **Systemic Effects**: 
    *   *Gastrointestinal Tract*: It causes significantly less gastric irritation compared to [[aspirin]] and does not typically cause gastric ulceration.
    *   *Cardiovascular & Respiratory*: At therapeutic doses, it has no clinically relevant effects on the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]], [[Examination of the Newborn#Respiratory System|respiratory system]], or acid-base balance.
    *   *Hematological*: It does not inhibit platelet function or alter blood coagulation, nor does it prolong bleeding time.

### Pharmacokinetics

The pharmacokinetic profile of Paracetamol determines its dosing schedule and potential for toxicity. 

*   **Absorption**: It is rapidly and well-absorbed following oral administration. It is available in multiple formulations, including oral, intravenous (IV), and rectal forms.
*   **Distribution**: Approximately 30% of the drug is bound to [[plasma proteins]]. It readily crosses the placental barrier and enters breast milk, but is considered safe for pregnant and lactating women.
*   **Metabolism**: It is extensively metabolized in the liver by hepatic microsomal enzymes. 
    *   *Major Pathways*: Under normal therapeutic doses, it undergoes phase II metabolism primarily via glucuronide conjugation (~60%) and sulfate conjugation (~20-38%) to form inactive metabolites.
    *   *Minor Pathway*: A small fraction (~5%) undergoes phase I oxidation by the cytochrome P450 system (specifically CYP2E1) to form a highly reactive and toxic intermediate known as N-acetyl-p-benzoquinone imine (NAPQI). 
*   **Excretion**: Paracetamol and its conjugated metabolites are primarily excreted via the kidneys into the urine. 

> [!warning] Diagram Alert
> Flowchart showing the hepatic metabolism of paracetamol, illustrating the major glucuronidation/sulfation pathways and the minor CYP2E1 oxidative pathway leading to NAPQI, culminating in glutathione detoxification versus hepatic necrosis in overdose

### Toxicity and Overdose Management

While safe at normal doses, Paracetamol has a narrow therapeutic window regarding hepatic safety.

*   **Mechanism of Toxicity**: At typical doses, the small amount of toxic NAPQI generated is rapidly detoxified by combining with the sulfhydryl groups of hepatic glutathione ([[Glutathione|GSH]]), forming a nontoxic mercapturic acid conjugate that is excreted. 
*   **Massive Overdose**: When taken in large doses (>10 g total, or >150-450 mg/kg), the primary sulfation and glucuronidation pathways become saturated. The excess drug is shunted to the CYP2E1 pathway, generating massive amounts of NAPQI. This depletes cellular glutathione stores. The unbound NAPQI covalently binds to macromolecules and hepatic proteins, leading to hepatocyte death and severe centrilobular necrosis (with periportal sparing).
*   **Risk Factors**: Patients with chronic alcoholism or a fasting state are at a higher risk of [[Alcohol Toxicity\|hepatotoxicity]] because [[Alcohol - Acute and Chronic|ethanol]] both induces CYP2E1 enzymes and depletes liver glutathione.
*   **Treatment / Antidote**: The specific antidote is N-acetylcysteine (NAC). It works effectively as a glutathione precursor and substitute to directly detoxify NAPQI and reduce the severity of hepatic necrosis.

### Dosage and Therapeutic Guidelines

| Feature | Details |
| :--- | :--- |
| **Typical Adult Dose** | 325 to 650 mg orally every 4 to 6 hours. |
| **Maximum Adult Dose** | Strictly restricted to 4000 mg/day (4 g/day). For individuals with heavy alcohol use, it is restricted to 2000 mg/day (2 g/day). |
| **Pediatric Dose** | 10-15 mg/kg per dose; no more than five doses should be administered in 24 hours. |
| **Preferred Indications** | Patients in whom aspirin is contraindicated (e.g., [[peptic ulcer disease]], children with viral illnesses due to risk of Reye's syndrome, patients with bleeding disorders, or pregnant women). |

### Easy-to-Remember Mnemonics

**Mnemonic for Paracetamol Properties: SAFE**
*   **S**afe for peptic ulcer patients and pregnancy (minimal GI irritation and bleeding risk)
*   **A**ntipyretic and Analgesic (but lacks anti-inflammatory action)
*   **F**atal hepatotoxicity in massive overdose 
*   **E**nzyme CYP2E1 forms the toxic NAPQI metabolite

**Mnemonic for Paracetamol Toxicity: ACT**
*   **A**ccumulation of NAPQI 
*   **C**entrilobular necrosis of the liver
*   **T**reatment is N-acetylcysteine

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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

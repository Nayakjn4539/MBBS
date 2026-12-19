---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 926
---

# Norfloxacin

**Norfloxacin** is a synthetic, second-generation **fluoroquinolone** antimicrobial agent. It is structurally related to **nalidixic acid** but is fluorinated, which significantly broadens its antimicrobial spectrum and enhances its tissue penetration. 

#### Mechanism of Action
Like other fluoroquinolones, **norfloxacin** exerts its bactericidal effect by targeting specific bacterial enzymes essential for DNA replication, transcription, repair, and recombination. 
*   **In Gram-negative bacteria:** The primary target is **DNA gyrase** (Topoisomerase II), which is responsible for introducing negative supercoils into the bacterial DNA to relieve the mechanical stress of positive supercoiling during replication. 
*   **In Gram-positive bacteria:** The primary target is **topoisomerase IV**, an enzyme that separates interlinked (catenated) daughter DNA molecules after DNA replication.

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of DNA gyrase and topoisomerase IV by norfloxacin, leading to the blockade of bacterial DNA replication and subsequent cell death

#### Pharmacokinetics
A defining characteristic of **norfloxacin** is that it **does not achieve adequate plasma concentrations** for the treatment of systemic infections. However, it concentrates heavily in specific local tissues and fluids, making it highly effective for localized conditions.

**Table: Pharmacokinetic Profile of Norfloxacin**

| Pharmacokinetic Parameter | Value/Characteristic |
| :--- | :--- |
| **Oral Bioavailability** | 35% – 45% |
| **Plasma Protein Binding** | 15% |
| **Volume of Distribution** | 2 L/kg |
| **Hepatic Metabolism** | ~25% |
| **Elimination Half-life (t½)** | 4 – 6 hours |
| **Major Excretion Route** | Renal excretion (partly un-metabolized) |
| **Routes of Administration** | Oral |

*   **Absorption Interference:** The oral absorption of **norfloxacin** is significantly reduced when ingested with divalent and trivalent cations (e.g., antacids containing **aluminum**, **[[magnesium]]**, or **[[calcium]]**, as well as **iron supplements** and **zinc supplements**).
*   **Metabolism:** It undergoes partial hepatic metabolism via **cytochrome P450 enzymes**. It can act as a CYP450 inhibitor, leading to potential drug interactions.

#### Clinical Indications
Because of its unique pharmacokinetic profile (high concentration in the urinary and gastrointestinal tracts but low systemic plasma levels), the use of **norfloxacin** is highly targeted:
1.  **Urinary Tract Infections (UTIs):** Highly effective for both uncomplicated and complicated UTIs caused by susceptible **Gram-negative bacteria** and some **Gram-positive bacteria**.
2.  **Genital Infections:** Used in the treatment of select bacterial infections of the genital tract.
3.  **Prophylaxis in High-Risk Situations:** Used as a prophylactic agent to decrease the risk of UTI before catheterization or instrumentation of the **[[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]]**.
4.  **[[Diarrhoea]] and Gastrointestinal Infections:** Frequently used as a fixed-dose combination therapy (**norfloxacin** + **[[metronidazole]]**) to treat infectious **diarrhoea** and cover both aerobic and anaerobic gastrointestinal pathogens.

#### Adverse Effects
**Norfloxacin** shares the general side effect profile of the **fluoroquinolone** class. While generally well-tolerated, some severe side effects restrict its use.

**Mnemonic for Fluoroquinolone Adverse Effects:** **PQRST**
*   **P** - **Photosensitivity** (patients should avoid direct sun exposure to prevent severe skin burns/rashes)
*   **Q** - **QT prolongation** (cardiac arrhythmias)
*   **R** - **Rash** 
*   **S** - **[[Seizures]]** (and other central nervous system symptoms like headache, dizziness, and hallucinations)
*   **T** - **Tendonitis** and **tendon rupture** (especially the Achilles tendon)

**Additional Systemic Effects:**
*   **Gastrointestinal:** Nausea, vomiting, abdominal pain.
*   **Hepatic:** Mild, reversible elevation in liver transaminases.
*   **Superinfections:** Increased risk of **Clostridium difficile infection** leading to **[[pseudomembranous colitis]]**.

#### Contraindications & Precautions
*   **Pregnancy and Lactation:** Contraindicated due to the risk of fetal harm and excretion in breast milk.
*   **Pediatric Population:** Avoided in children and adolescents (typically under 18 years) due to the risk of **cartilage damage** and **arthropathy** affecting weight-bearing joints.
*   **Neurological Disorders:** Used with extreme caution in patients with a history of **[[epilepsy]]** or predisposed to **seizures**. 
*   **Concomitant Medications:** Due to its CYP450 inhibitory effects, extreme caution must be used if administered with drugs like **theophylline**, as it can increase the risk of toxicity.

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

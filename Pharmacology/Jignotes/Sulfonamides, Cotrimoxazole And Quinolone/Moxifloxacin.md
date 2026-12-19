---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 932
---

# Moxifloxacin

Moxifloxacin is a highly potent, long-acting, advanced-generation fluoroquinolone (often classified as a fourth-generation or respiratory fluoroquinolone). It possesses enhanced activity against gram-positive organisms, anaerobes, and mycobacteria.

> [!warning] Diagram Alert
> flowchart showing moxifloxacin inhibiting bacterial dna gyrase and topoisomerase iv leading to dna damage and cell death

#### Mechanism of Action
Like other [[Fluroquinolones|fluoroquinolones]], moxifloxacin exerts its bactericidal action by targeting and inhibiting essential bacterial enzymes required for DNA synthesis and supercoiling:
*   **Topoisomerase IV**: The primary target in gram-positive bacteria. Inhibition prevents the separation of interlinked (catenated) daughter DNA molecules during cell division.
*   **DNA gyrase (Topoisomerase II)**: The primary target in gram-negative bacteria. Inhibition prevents the relaxation of positively supercoiled DNA, which is required for normal transcription and replication.

#### Antibacterial Spectrum
Moxifloxacin has an expanded spectrum of activity compared to older agents like [[ciprofloxacin]]:
*   **Gram-Positive Bacteria:** Excellent coverage against *Streptococcus pneumoniae* (including beta-lactam and macrolide-resistant strains) and *[[Staphylococcus aureus]]*.
*   **Anaerobes:** Effective against gram-negative anaerobes like *Bacteroides fragilis* and *Prevotella species*.
*   **Atypical Organisms:** Highly active against *[[Mycoplasma pneumoniae]]*, *[[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]]*, and *Chlamydia pneumoniae*.
*   **Mycobacteria:** It is the most potent fluoroquinolone against *[[Mycobacterium tuberculosis]]* and also covers *Mycobacterium avium complex* (MAC).
*   *Note:* It has poor coverage against *[[Pseudomonas aeruginosa]]* and is not recommended for hospital-acquired pneumonia caused by this pathogen.

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of moxifloxacin makes it unique among the fluoroquinolones.

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Well absorbed orally with a high bioavailability exceeding 90%. Absorption is significantly reduced by divalent/trivalent cations (e.g., antacids containing aluminum/magnesium, [[sucralfate]], and dietary supplements containing iron, zinc, or calcium). |
| **Distribution** | Distributes well into most tissues and body fluids, accumulating in macrophages and polymorphonuclear leukocytes (making it highly effective against intracellular organisms). |
| **Metabolism** | Primarily undergoes hepatic metabolism. |
| **Excretion** | Exhibits maximum hepatic excretion. Unlike most other fluoroquinolones, it is **not** concentrated well in the urine. |
| **Half-life ($t_{1/2}$)** | Long elimination half-life (10–15 hours), which permits convenient **once-daily dosing**. |

*Clinical Pearl:* Because of its extensive hepatic metabolism and minimal renal excretion, **no dose modification is needed in renal disease**. Conversely, it should not be given to patients with severe [[Chronic Liver Disease|liver disease]].

#### Therapeutic Uses
Due to its specific tissue distribution and spectrum, moxifloxacin is utilized for specific clinical indications:

1. **Respiratory Tract Infections:** Widely used as a "respiratory fluoroquinolone" for community-acquired pneumonia (CAP), acute exacerbations of [[chronic bronchitis]], and acute bacterial sinusitis.
2. **[[Tuberculosis]] (TB):** Serves as a crucial second-line agent for drug-susceptible TB and is extensively utilized as a core drug in the treatment of multidrug-resistant tuberculosis (MDR-TB). Routine use for community infections should be discouraged in patients with undiagnosed TB to prevent the development of fluoroquinolone-resistant TB strains.
3. **Intra-abdominal Infections:** Used for mild-to-moderate intra-abdominal infections (though increasing *Bacteroides fragilis* resistance is a concern if there is prior fluoroquinolone exposure).
4. **Ocular Infections:** Available as a 0.5% topical eye drop for bacterial [[conjunctivitis]]. 

*Important Restriction:* Because moxifloxacin does not achieve adequate concentrations in the urine, it is **not used for [[Treatment of Urinary Tract Infections|urinary tract infections]]** (UTIs).

#### Adverse Effects 
While generally well-tolerated, moxifloxacin shares class-specific side effects with other fluoroquinolones alongside some specific concerns:

*   **Cardiac Toxicity:** Can cause prolongation of QTc interval. It is strongly contraindicated in patients predisposed to arrhythmias or those receiving concurrent proarrhythmic drugs (e.g., amitriptyline, amiodarone).
*   **Gastrointestinal Disturbances:** Nausea, vomiting, and diarrhea. 
*   **Central Nervous System (CNS) Effects:** Headache, dizziness, and a lowered seizure threshold. It should be avoided in patients with a history of [[epilepsy]] or conditions predisposing to seizures.
*   **Musculoskeletal Toxicity:** Risk of tendonitis and tendon rupture (especially the Achilles tendon). 
*   **Dermatological:** Photosensitivity (though less common with moxifloxacin than with some older agents like sparfloxacin).

> **Mnemonic for Fluoroquinolone Side Effects: PQRST**
> *   **P** - **Photosensitivity**
> *   **Q** - **QT prolongation**
> *   **R** - **Rash**
> *   **S** - **[[Seizures]]**
> *   **T** - **Tendonitis** / **Tendon rupture**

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

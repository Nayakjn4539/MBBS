---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 903
---
# Antibacterials that Inhibit DNA Gyrase

### [[Fluroquinolones|Fluoroquinolones]] and Quinolones

Fluoroquinolones and Quinolones are a major class of synthetic antimicrobial agents that exert their antibacterial effects by targeting and disrupting the spatial arrangement of bacterial DNA. 

#### Mechanism of Action
These drugs act by inhibiting key bacterial enzymes involved in DNA replication, transcription, and repair. The activity is generally bactericidal and exhibits concentration-dependent killing.
*   **Target in Gram-Negative Bacteria**: DNA gyrase (Topoisomerase II). DNA gyrase is responsible for introducing negative supercoils into the bacterial DNA to combat the excessive positive supercoiling that occurs during normal DNA replication. The drugs form a drug-metal complex with the enzyme and DNA, inhibiting gyrase-mediated supercoiling.
*   **Target in Gram-Positive Bacteria**: Topoisomerase IV. This enzyme separates (decatenates) interlinked daughter DNA molecules that are the product of DNA replication.

> [!warning] Diagram Alert
> Schematic showing the action of DNA gyrase and Topoisomerase IV on bacterial DNA and the site of inhibition by fluoroquinolones

#### Classification and Antibacterial Spectrum
Modifications to the quinolone nucleus have led to successive generations with steadily improving activity, tissue penetration, and broadened coverage.

*   **First-Generation Compounds**
    *   *Examples*: Nalidixic acid, Cinoxacin
    *   *Spectrum*: Narrow-spectrum agents active against aerobic gram-negative bacilli, mostly Enterobacteriaceae.
*   **Second-Generation Compounds**
    *   *Examples*: [[Ciprofloxacin]], [[Norfloxacin]], [[Ofloxacin]]
    *   *Spectrum*: Improved intracellular penetration and broader coverage. Active against Enterobacteriaceae, [[Pseudomonas aeruginosa]], [[Haemophilus influenzae]], Neisseria spp, and atypical organisms like Chlamydia spp, [[Mycoplasma Pneumoniae|Mycoplasma]], and Legionella spp.
*   **Third-Generation Compounds**
    *   *Examples*: [[Levofloxacin]]
    *   *Spectrum*: Maintains the spectrum of second-generation agents but features improved activity against Streptococcus spp (including Streptococcus pneumoniae), methicillin-susceptible [[Staphylococcus aureus]] (MSSA), Stenotrophomonas maltophilia, and Mycobacterium spp.
*   **Fourth-Generation Compounds**
    *   *Examples*: [[Moxifloxacin]], [[Gemifloxacin]], Delafloxacin
    *   *Spectrum*: Enhanced gram-positive activity (Staphylococcus and Streptococcus). Provides coverage against anaerobic organisms (e.g., Bacteroides fragilis, Prevotella spp). 
    *   *Note*: Delafloxacin also maintains activity against Pseudomonas aeruginosa and covers methicillin-resistant Staphylococcus aureus (MRSA).

#### Pharmacokinetics
*   **Absorption**: Generally well absorbed following oral administration. Bioavailability is excellent for most agents.
*   **Distribution**: Accumulates well in tissues such as the kidney, prostate, and lung. They are highly concentrated in phagocytes. Ofloxacin is notable for crossing the Blood-Brain Barrier.
*   **Metabolism & Excretion**: 
    *   Ciprofloxacin and Norfloxacin are eliminated partly by hepatic metabolism via [[cytochrome P450]] enzymes and partly by renal excretion.
    *   Levofloxacin has maximum oral bioavailability and undergoes predominant renal excretion, making it highly effective for urinary tract infections.
    *   Moxifloxacin undergoes maximum hepatic excretion and is therefore not concentrated well in the urine, rendering it ineffective for urinary tract infections.

#### Adverse Effects
Fluoroquinolones share a similar side effect profile. Due to increasing resistance and boxed warnings, they are often reserved for patients who lack alternative treatment options (e.g., severe β-lactam allergies) or used as definitive therapy once susceptibilities are confirmed.

**Mnemonic to remember Major Side Effects: PQRST**
*   **P** - Photosensitivity (predisposes patients to severe sunburns; sunscreen is advised)
*   **Q** - QTc prolongation (especially Moxifloxacin; poses a risk for arrhythmias like Torsades de Pointes)
*   **R** - Rash and other hypersensitivity reactions
*   **S** - [[Seizures]] (Central nervous system toxicity including headache and dizziness; risk of seizures increases particularly when co-administered with theophylline or NSAIDs)
*   **T** - Tendonitis and Tendon rupture (especially the Achilles tendon; risk is higher in elderly patients or those on concurrent corticosteroids)

*Other Important Adverse Effects:*
*   **Gastrointestinal**: Nausea, vomiting, diarrhea. Broad-spectrum nature increases the risk of [[Clostridium difficile]] superinfection.
*   **Cartilage Damage**: Use is generally avoided in pregnancy and in children due to the risk of damage to growing articular cartilage (arthropathy).

#### Important Drug Interactions
*   **Absorption Interference**: Co-administration with multivalent cations (e.g., aluminium and magnesium antacids, calcium, iron, or zinc supplements) severely decreases gastrointestinal absorption.
*   **Enzyme Inhibition**: Ciprofloxacin is a potent inhibitor of cytochrome P450 enzymes (specifically CYP1A2). This can lead to decreased clearance and subsequent toxicity of drugs like theophylline.

#### Clinical Uses
| Clinical Condition | Preferred Fluoroquinolones / Notes |
| :--- | :--- |
| **Urinary Tract Infections (UTI)** | Ciprofloxacin, Levofloxacin, Norfloxacin. (Avoid Moxifloxacin). |
| **Community-Acquired Pneumonia (CAP)** | "Respiratory Fluoroquinolones" (Levofloxacin, Moxifloxacin, Gemifloxacin) are excellent due to their activity against S. pneumoniae and atypical pathogens. |
| **Traveler's Diarrhea / Typhoid** | Ciprofloxacin is a drug of choice for enteric infections caused by Salmonella, Shigella, E. coli, and Campylobacter. |
| **Multidrug-Resistant Tuberculosis (MDR-TB)** | Levofloxacin and Moxifloxacin are increasingly used as second-line agents. |
| **Pseudomonal Infections** | Ciprofloxacin and Ceftazidime can be used for severe infections. |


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

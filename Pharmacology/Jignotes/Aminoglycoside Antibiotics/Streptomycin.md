---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 981
---

# Streptomycin

**Streptomycin** is the very first aminoglycoside antibiotic, originally isolated from *Streptomyces griseus*. While it was extensively used in the past, its clinical application is now relatively restricted, primarily serving as a key agent in the treatment of [[tuberculosis]] and a few specific bacterial infections. 

#### Mechanism of Action
Like other [[aminoglycosides]], streptomycin is a bactericidal agent. 
* **Target:** It irreversibly binds to the 30S ribosomal subunit of the bacterial ribosome.
* **Action:** It freezes initiation of translation, interferes with polysome formation, and causes misreading of the [[Transcription|messenger RNA]] (mRNA) code, thereby inhibiting bacterial protein synthesis.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of streptomycin: Entry into the bacterial cell -> Binding to the 30S ribosomal subunit -> Misreading of mRNA code -> Inhibition of protein synthesis -> Bactericidal effect

#### Antimicrobial Spectrum
Streptomycin has a relatively narrow antimicrobial spectrum and is far less potent than newer aminoglycosides. 
* **Highly Sensitive Organisms:** *[[Mycobacterium tuberculosis]]*, *[[Yersinia pestis]]* (plague), *[[Francisella tularensis]]* (tularemia), *[[Brucella]]*, *[[Haemophilus ducreyi]]*, and *[[Nocardia]]*.
* **Resistant/Unaffected Organisms:** *[[Pseudomonas Aeruginosa|Pseudomonas]]*, anaerobic bacteria, and most strains of *[[Escherichia coli]]*, *[[Haemophilus influenzae]]*, *[[Vibrio cholerae]]*, *[[Shigella]]*, and *[[Klebsiella]]* are generally unaffected or require excessively high concentrations.

#### Resistance and "Streptomycin Dependence"
* **Rapid Resistance:** Bacteria can rapidly develop resistance to streptomycin through a one-step mutation or the acquisition of plasmids that code for aminoglycoside-modifying enzymes. *M. tuberculosis* quickly becomes resistant if the drug is used as monotherapy.
* **Streptomycin dependence:** A unique phenomenon where certain bacterial mutants actually require streptomycin to grow. In these strains, the antibiotic-induced misreading of the genetic code has become a functional necessity for the organism's survival.

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Not absorbed orally; must be administered via intramuscular (IM) or intravenous (IV) injection. |
| **Distribution** | Poor penetration into the [[cerebrospinal fluid]] (CSF). Crosses the placental barrier. |
| **Elimination** | Excreted almost entirely unchanged in the urine via [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]]. |
| **Dose Adjustments** | Required in patients with renal impairment. |

#### Clinical Uses and Dosage
Currently, the use of streptomycin is reserved for specific, often severe, infections. 

1. **Tuberculosis (TB):** Used as a first-line parenteral drug for specific TB regimens and multidrug-resistant tuberculosis (MDR-TB). 
   * *Dose:* 1 g (or 0.75 g in patients >50 years old) IM once daily or thrice weekly for 30–60 days.
2. **Subacute Bacterial Endocarditis (SABE):** Combined with penicillin, [[ampicillin]], or [[vancomycin]] to achieve a synergistic effect against *Enterococcus* and *Streptococcus viridans*. (Note: [[Gentamicin]] is often preferred today). 
   * *Duration:* 4-6 weeks.
3. **[[Plague]]:** Considered highly efficacious and rapidly curative. Used alone or in combination with a tetracycline.
   * *Duration:* 7–12 days.
4. **[[Tularemia]]:** Remains the drug of choice for this rare disease.
   * *Duration:* 7–10 days.
5. **[[Brucellosis]]:** Administered in combination with an oral tetracycline (such as [[doxycycline]]) for synergistic bacterial clearance. 

> **Mnemonic for Streptomycin Uses:**
> **P**lease **T**ake **T**B **B**ugs **S**eriously!
> * **P**lague
> * **T**ularemia
> * **T**uberculosis
> * **B**rucellosis
> * **S**ABE (Subacute Bacterial Endocarditis)

#### Adverse Effects & Contraindications
Like all aminoglycosides, streptomycin carries a risk of severe toxicity, though its profile differs slightly from others in the class:
* **[[Ototoxicity]]:** Highly toxic to the cranial nerve VIII. It primarily causes **vestibular damage** (manifesting as vertigo, ataxia, and loss of balance) rather than auditory hearing loss.
* **Nephrotoxicity:** Causes dose-dependent renal damage, though it is notably the **least nephrotoxic** of all aminoglycosides.
* **Local Reactions:** Pain at the injection site is very common. 
* **Neurological:** Occasional reports of paraesthesias and [[scotoma]] (blind spots in vision).
* **Pregnancy Contraindication:** Strictly contraindicated during pregnancy because it crosses the placenta and carries a high risk of causing permanent fetal ototoxicity (deafness).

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

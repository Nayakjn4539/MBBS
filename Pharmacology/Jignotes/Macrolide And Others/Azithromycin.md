---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 990
---

# Azithromycin

Azithromycin is an advanced, broad-spectrum macrolide antibiotic that is frequently preferred over [[erythromycin]] due to its extended half-life, superior tissue penetrability, and a far better side-effect profile. 

#### Mechanism of Action
* Acts as a protein synthesis inhibitor by reversibly binding to the 50S ribosomal subunit of sensitive bacteria.
* It specifically blocks the A-site on the ribosome, preventing the translocation of the peptide chain during translation and ultimately halting bacterial replication.

> [!warning] Diagram Alert
> Flowchart illustrating the binding of azithromycin to the 50S ribosomal subunit, blockage of the A-site, and subsequent halt of bacterial protein synthesis

#### Pharmacokinetics (ADME)
* **Absorption:** It is well absorbed after oral administration, but it should be administered 1 hour before or 2 hours after food, as food decreases its bioavailability.
* **Distribution:** It exhibits a very wide tissue distribution and achieves an exceptionally high intracellular concentrationâ€”much higher than erythromycinâ€”making it highly effective against intracellular pathogens. It does not cross the Blood-Brain Barrier.
* **Metabolism & Excretion:** It does not undergo conversion to an active metabolite and boasts a remarkably long half-life of approximately 68 hours, which permits convenient single daily dosing. Less than 10% of the drug is excreted in the urine, meaning it relies primarily on non-renal pathways (such as biliary excretion) for elimination.

#### Antimicrobial Spectrum
* **Gram-positive organisms:** Covers streptococci and staphylococci, similar to other macrolides.
* **Gram-negative organisms:** It is significantly more active against *[[Haemophilus influenzae]]* compared to erythromycin and [[clarithromycin]].
* **Atypical organisms:** Highly effective against *[[Chlamydia trachomatis]]*, *[[Mycoplasma pneumoniae]]*, and *Mycobacterium avium complex* (MAC).
* **Protozoa:** Exhibits notable activity against *[[Toxoplasma gondii]]* and *[[Babesia]]*.

#### Clinical Indications and Dosing

| Disease / Infection | Typical Dosage Regimen |
| :--- | :--- |
| **Respiratory Tract Infections** (e.g., community-acquired pneumonia, pharyngitis, tonsillitis, [[acute otitis media]], acute exacerbation of chronic bronchitis) | 500 mg loading dose on day 1, followed by 250 mg daily for days 2-5. In children: 10 mg/kg on day 1, then 5 mg/kg for days 2-5 (or a single 30 mg/kg dose for [[otitis media]]). Alternatively, 500 mg once daily for 3 days is sufficient for most typical infections. |
| **[[Sexually Transmitted Diseases]]** | *[[Chancroid]]* and *Chlamydia trachomatis* [[urethritis]]: 1 g oral as a single dose. *[[Lymphogranuloma venereum]]* and *[[Granuloma inguinale]]*: 1 g orally once weekly for 3 weeks. |
| **Mycobacterium avium complex (MAC)** | Used in combination with at least one other drug for both the prophylaxis and treatment of MAC in [[HIV  AIDS\|HIV]]/[[AIDS]] patients. |
| **[[Typhoid fever]]** | Effective for multi-drug resistant typhoid fever in patients allergic to cephalosporins. |
| **[[Babesiosis]]** | Used effectively in combination with [[atovaquone]]. |

#### Adverse Effects
Azithromycin is known to be much better tolerated than erythromycin.
* **Gastrointestinal disturbances:** Mild gastric upset, [[Chronic abdominal pain|abdominal pain]], nausea, and [[Epidemiology & control of acute diarrheal disease\|diarrhea]] can occur, but these are notably less severe and less frequent than with erythromycin.
* **Cardiac Effects:** Like many macrolides, it is associated with QTc prolongation, which poses a risk for dangerous [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].
* **Neurological/Otological:** Headache, dizziness, and reversible [[ototoxicity]] can occur, especially at higher doses.

#### Drug Interactions
* **Crucial distinction:** Unlike erythromycin and clarithromycin, azithromycin does *not* inhibit the hepatic CYP3A4 enzyme.
* Consequently, dangerous [[drug interactions]] with medications normally metabolized by CYP3A4 (such as theophylline, [[carbamazepine]], [[Warfarin Sodium|warfarin]], terfenadine, and [[cisapride]]) are highly unlikely and rare, though general clinical caution may still be exercised.

#### Easy to Remember Mnemonic: **AZITHRO**
* **A** - **Atypical pathogens** highly susceptible (*Chlamydia*, *Mycoplasma*)
* **Z** - **Zero** CYP3A4 inhibition (much safer drug interaction profile)
* **I** - **Intracellular concentration** is remarkably high
* **T** - **Three to five days** of treatment is usually sufficient due to its long half-life
* **H** - ***Haemophilus influenzae*** (demonstrates better activity than older macrolides)
* **R** - **Respiratory tract infections** are a primary indication
* **O** - **Ototoxicity** and **QTc prolongation** are key adverse effects to watch out for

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

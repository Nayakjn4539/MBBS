---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 988
---

# Roxithromycin

### Roxithromycin: Overview

Roxithromycin is a semisynthetic, longer-acting, and acid-stable macrolide antibiotic. It is structurally and pharmacologically related to [[erythromycin]] but has been modified to improve its pharmacokinetic profile, particularly its absorption and half-life, making it a highly effective and convenient alternative in clinical practice. 

> [!warning] Diagram Alert
> Flowchart comparing the chemical stability and half-life of Erythromycin versus Roxithromycin in the gastrointestinal tract

### Mechanism of Action
Like other macrolide antibiotics, roxithromycin acts as a protein synthesis inhibitor.
* **Target:** Binds reversibly to the 50S subunit of the bacterial ribosome.
* **Action:** It blocks the A-site and prevents the translocation step of protein synthesis, leading to premature termination of the amino acid chain and subsequent bacterial growth inhibition.
* **Effect:** It is primarily a bacteriostatic agent but can be bactericidal at higher concentrations against highly susceptible organisms.

### Antimicrobial Spectrum
The [[Halogens as disinfectant#Antimicrobial Spectrum|antimicrobial spectrum]] of roxithromycin closely resembles that of erythromycin. It is primarily active against:
* Gram-positive cocci (e.g., *Streptococcus pneumoniae*, *[[Staphylococcus aureus]]*)
* Atypical pathogens (e.g., *[[Mycoplasma pneumoniae]]*, *[[Chlamydia trachomatis]]*)
* Various organisms responsible for upper and lower respiratory tract infections.

### Pharmacokinetics

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Exhibits good enteral absorption. Unlike erythromycin, it is acid-stable and does not degrade rapidly in gastric acid. |
| **Plasma Half-Life (t½)** | Averages around 12 hours. |
| **Dosing Frequency** | The prolonged half-life makes it highly suitable for twice-daily (BD) dosing. |

### Clinical Indications
Roxithromycin is widely used as a reliable alternative to erythromycin for treating a variety of infections:

* **Respiratory tract infections**: Includes community-acquired pneumonia, bronchitis, and pharyngitis.
* **ENT infections**: Ear, nose, and throat infections (e.g., [[otitis media]], tonsillitis).
* **Skin and soft tissue infections**: Such as [[impetigo]], [[cellulitis]], and infected wounds.
* **Genital tract infections**: Specifically useful for atypical infections like non-gonococcal [[urethritis]].

**Mnemonic to remember Roxithromycin indications: REST**
* **R**espiratory infections
* **E**NT infections
* **S**kin & Soft tissue infections
* **T**ract infections (Genital)

### Dosage and Administration
Proper administration in relation to food is critical for optimal efficacy. 

* **Adult Dose:** 150–300 mg twice daily (BD).
* **Pediatric Dose:** 2.5–5 mg/kg twice daily (BD).
* **Administration Instruction:** Must be taken orally, strictly **30 minutes before meals** to ensure optimal absorption.

### Common Brand Names and Formulations
Available in various oral formulations to suit both adult and pediatric populations:
* **Tablets:** 150 mg, 300 mg
* **Kid Tablets (dispersible/chewable):** 50 mg
* **Liquid/Suspension:** 50 mg / 5 ml
* **Popular Trade Names:** ROXID, ROXIBID, RULIDE, ROXEM.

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

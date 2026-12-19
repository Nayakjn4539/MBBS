---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 320
---

# Des-Amino Oxytocin

Please note that specific information regarding 'Des-Amino Oxytocin' is not found in the provided sources, so I have drawn on my external medical knowledge to answer your query. I have also integrated relevant principles about the parent compound, oxytocin, derived from the sources. You may want to independently verify the external information.

### Des-Amino Oxytocin (Demoxytocin)

**Overview**
Des-amino oxytocin (also known as demoxytocin) is a synthetic analogue of the endogenous peptide hormone [[oxytocin]]. It is structurally modified by the removal of the amino group from the terminal cysteine residue of the oxytocin molecule. This specific alteration renders the drug resistant to degradation by oxytocinase, the enzyme responsible for the rapid breakdown of natural oxytocin in the body. This resistance grants it a longer half-life and makes it uniquely suitable for transmucosal administration.

**Mechanism of Action**
Like native oxytocin, des-amino oxytocin functions as an oxytocic or ecbolic agent, meaning it stimulates uterine contractions.
*   **Receptor Binding**: It acts as an agonist at specific [[G Proteins\|G protein-coupled receptors]] ([[G Proteins|GPCRs]]) located on the myometrium of the [[uterus]].
*   **Intracellular Signaling**: Activation of these receptors couples to the Gq protein, which activates the phospholipase C (PLC) pathway. This generates the second messengers inositol 1,4,5-trisphosphate (IP3) and diacylglycerol (DAG), leading to the rapid release of intracellular [[calcium]].
*   **Muscle Contraction**: The resulting elevation in intracellular calcium triggers the contraction of uterine smooth muscle, effectively increasing the frequency, amplitude, and duration of uterine contractions.

**Pharmacokinetics**
*   **Administration**: While natural oxytocin is given intravenously or intramuscularly due to poor oral absorption, des-amino oxytocin is formulated for transmucosal absorption, typically administered via buccal or sublingual tablets.
*   **Metabolism**: It successfully bypasses the rapid destruction by oxytocinase seen with natural oxytocin, resulting in a more prolonged and sustained duration of action.

**Clinical Uses**
The indications for des-amino oxytocin mirror those of standard oxytocin in obstetrical practice:
*   **[[Indications and Contraindications of Labour#Induction of Labor|Induction of labor]]**: It can be used to initiate labor, although intravenous oxytocin via a calibrated infusion pump generally remains the standard of care for precise dose titration and maternal-fetal monitoring.
*   **Augmentation of labor**: Utilized when spontaneous labor is abnormally slow or not progressing adequately.
*   **Prevention and treatment of [[postpartum hemorrhage]]**: Administered after delivery to maintain adequate uterine tone and control bleeding.
*   **[[Breast feeding problems#Breast Engorgement|Breast engorgement]]**: Oxytocic drugs stimulate the myoepithelial cells surrounding the alveoli of the mammary glands, promoting the [[milk ejection reflex]] (let-down reflex).

**Adverse Effects**
The adverse effects are largely dose-dependent extensions of its pharmacological action and are identical to the risks of excessive oxytocin:
*   **Uterine hyperstimulation**: Excessive stimulation can lead to overly frequent contractions (more than 5 contractions in a 10-minute interval) or uterine tetany.
*   **[[Uterine rupture]]**: A severe and potentially fatal consequence of hyperstimulation or unrecognized obstructed labor.
*   **Fetal distress**: Sustained uterine contractions impair uteroplacental blood flow, leading to fetal hypoxia and distress.
*   **Water intoxication**: Because oxytocin and its analogues are structurally related to [[antidiuretic hormone]] (ADH), high doses can exert cross-reactivity at renal receptors. This causes significant water retention and potentially fatal [[hyponatremia]].

**Contraindications**
*   [[Cephalopelvic disproportion]]
*   Fetal distress (in situations where vaginal delivery is not imminent)
*   History of previous [[cesarean section]] or classical uterine scar (due to the high risk of uterine rupture)
*   [[Placenta previa]] or [[Indeterminate Bleeding and Vasa Previa#Vasa Previa|vasa previa]]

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

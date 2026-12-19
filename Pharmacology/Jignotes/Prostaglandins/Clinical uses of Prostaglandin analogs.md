---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 147
---

### Clinical Uses of Prostaglandin Analogs

Prostaglandin analogs are synthetic derivatives of endogenous prostaglandins designed to have greater stability, prolonged half-lives, and higher tissue specificity. They exert diverse pharmacological effects across multiple organ systems and are widely used in clinical practice for gastrointestinal disorders, obstetrics and gynecology, ophthalmology, and [[cardiovascular diseases]].

> [!warning] Diagram Alert
> flowchart showing the arachidonic acid pathway, major prostaglandin synthesis pathways (COX-1/COX-2), and the specific receptor targets for various prostaglandin analogs

#### 1. Prostaglandin E1 (PGE1) Analogs
PGE1 analogs primarily promote vasodilation, smooth muscle relaxation, and gastric cytoprotection. 

*   **[[Misoprostol]]**:
    *   **[[Peptic Ulcer Disease]]**: Used for the prevention and treatment of NSAID-induced peptic ulcers. It acts by binding to the EP3 receptor, which inhibits gastric acid secretion from [[parietal cells]] and stimulates the secretion of protective gastric mucus and bicarbonate.
    *   **[[Physiology/Jignotes/Contraception/Medical Termination of Pregnancy]]**: Administered in combination with [[Corticosteroid Antagonists#Mifepristone|mifepristone]] (an antiprogestin) to induce uterine contractions and expel uterine contents.
*   **Alprostadil**:
    *   **[[Erectile Dysfunction]]**: Used as a second-line therapy (via intracavernosal injection or transurethral suppository) for impotence to induce direct vasodilation of the corpus cavernosum.
    *   **Congenital Heart Defects**: Administered as an intravenous continuous infusion to neonates to ensure the maintenance of patent ductus arteriosus until corrective surgical intervention can be performed.

#### 2. Prostaglandin E2 (PGE2) Analogs
PGE2 analogs possess potent oxytocic actions and stimulate uterine smooth muscle contraction and cervical ripening.

*   **Dinoprostone**:
    *   **Labor Induction**: Formulated as a vaginal insert or cervical gel, it is utilized locally to soften, efface, and dilate the cervix (cervical ripening) to facilitate the [[Amniotic Fluid Disorders|induction of labor]].
    *   **Mid-trimester Abortion**: Used as an abortifacient in cases of missed abortion or intrauterine fetal death.

#### 3. Prostaglandin F2α (PGF2α) Analogs
PGF2α analogs are known for their profound effects on intraocular pressure and uterine myometrial contraction.

*   **Latanoprost, Bimatoprost, and Travoprost**:
    *   **Open-Angle Glaucoma**: Applied as topical ophthalmic drops. They lower intraocular pressure by increasing the uveoscleral outflow of [[aqueous humor]].
    *   **Eyelash Hypotrichosis**: Bimatoprost is additionally indicated for cosmetic enhancement to increase the length, thickness, and darkness of eyelashes.
*   **Carboprost (Carboprost Tromethamine)**:
    *   **[[Postpartum Hemorrhage]]**: Administered intramuscularly to control severe bleeding refractory to first-line agents like [[oxytocin]] or methylergometrine.
    *   Causes strong myometrial contraction leading to uterine hemostasis.

#### 4. Prostaglandin I2 (PGI2) Analogs / Prostacyclin
PGI2 analogs (also known as [[prostacyclin]]) are highly potent vasodilators and powerful inhibitors of [[Platelets|platelet aggregation]].

*   **Epoprostenol**:
    *   **[[Pulmonary Arterial Hypertension]]**: Used as a continuous intravenous infusion to significantly reduce pulmonary vascular resistance, improving exercise capacity and delaying clinical worsening in severe cases.
    *   **[[Dialysis]] and [[Cardiopulmonary Bypass]]**: Occasionally used to prevent platelet aggregation inside artificial extracorporeal circuits.

---

### Summary Table of Prostaglandin Analogs

| Drug Name | Prostaglandin Class | Primary Clinical Use(s) | Mechanism/Action |
| :--- | :--- | :--- | :--- |
| **Misoprostol** | PGE1 | NSAID-induced ulcers, Medical abortion | Gastric cytoprotection, Uterine contraction |
| **Alprostadil** | PGE1 | [[Patent ductus arteriosus]], Erectile dysfunction | Vasodilation |
| **Dinoprostone** | PGE2 | Cervical ripening, Induction of labor | Local collagenase activation, Myometrial contraction |
| **Latanoprost** | PGF2α | [[Glaucoma]] | Increases uveoscleral aqueous humor outflow |
| **Bimatoprost** | PGF2α | Glaucoma, Eyelash hypotrichosis | Increases uveoscleral aqueous humor outflow |
| **Carboprost** | PGF2α | Postpartum hemorrhage | Intense myometrial contraction |
| **Epoprostenol** | PGI2 (Prostacyclin) | Pulmonary arterial hypertension | Pulmonary vasodilation, Anti-platelet aggregation |

> **Mnemonic for Prostaglandin Analogs**
> *   **1 AM**: PGE**1** analogs are **A**lprostadil and **M**isoprostol.
> *   **2 D**eliver: PGE**2** analog is **D**inoprostone (used for labor/delivery).
> *   **PROST** for the Eye: PG**F2α** analogs end in "-prost" (**Latanoprost**, **Bimatoprost**) and are used for glaucoma (Exception: **Carboprost** is for PPH).
> *   **I**nhaled/IV **E**poprostenol: PG**I2** analog is **E**poprostenol.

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

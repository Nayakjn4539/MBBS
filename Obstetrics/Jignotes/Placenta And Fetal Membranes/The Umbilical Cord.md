---
status: pending
tags: []
subject: Obstetrics
topic: Placenta And Fetal Membranes
up: 27
---
### THE UMBILICAL CORD
The umbilical cord (or funis) serves as the vital connecting link between the [[Human Chorionic Gonadotropin|fetus]] and the placenta. It acts as the conduit through which fetal blood flows to and from the placentafor nutrient and gas exchange, extending from the fetal umbilicus to the fetal surface of theplacenta.

#### Development
- The umbilical cord develops from the connective stalk or body stalk, which is a band of mesoblastic tissue initially stretching between the embryonic disc and the chorion.
- Due to the cephalocaudal folding of the embryo and the simultaneous rapid enlargement of the amniotic cavity, the amnioectodermal junction converges on the ventral aspect of the fetus.
- As the amniotic cavity distends with fluid, it obliterates the exocoelom, fuses with the chorion laeve, and envelops the body stalk, forming the umbilical cord.

#### Anatomy and Structure
By term, the mature umbilical cord consists of specific anatomical components:
1. **Covering epithelium**: The cord is lined by a single layer of amniotic epithelium, which undergoes stratification similar to the fetal epidermis at term.
2. **Wharton’s jelly**: This is a specialized connective tissue consisting of elongated cells in a gelatinous fluid. It is formed by the mucoid degeneration of extraembryonic mesodermal cells. It is highly rich in [[mucopolysaccharides]] and functions as a protective cushion around the delicate umbilical vessels.
3. **Blood Vessels**:
   - Normally contains **two umbilical arteries** (carrying deoxygenated blood from the fetus to the placenta) and **one umbilical vein** (carrying oxygenated blood from the placenta to the fetus).
   - Early in embryonic development, there are two umbilical veins, but the right umbilical vein disappears early, leaving only the original left vein.
1. **Remnants (Occasional)**:
   - **Obliterated vitelline duct** (the intra-abdominal portion of this duct occasionally remains patent, forming a Meckel diverticulum).
   - **Obliterated allantois**.

> **Mnemonic:**
> To remember the normal vessel count in the umbilical cord, remember **AVA** (like the name): **A**rtery, **V**ein, **A**rtery (Two arteries, one vein).

> [!warning] Diagram Alert
> cross section of a term umbilical cord showing two umbilical arteries, one umbilical vein, and surrounding protective wharton's jelly

#### Normal Characteristics
- **Length:** The average length of the cord at term is 40–70 cm (average is generally accepted as 50–60 cm).
- **Insertion:** Typically attaches at or near the center of the fetal surface of the placenta.
- **Folds:** The cord naturally contains twists and folds called the Folds of Hoboken.

#### Abnormalities of the Umbilical Cord
Abnormalities in cord development or structure can lead to significant obstetrical and neonatal complications.
##### 1. Length Abnormalities
The length of the cord can profoundly impact fetal outcomes during pregnancy and labor.

| **Cord Type**  | **Definition**  | **Clinical Associations / Complications**                                                                                                                                |
| :------------- | :-------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Short Cord** | Length < 30 cm  | Intrauterine Growth Restriction (IUGR), abnormal lie or presentation, congenital malformations, premature placental separation (abruptio placentae), and fetal distress. |
| **Long Cord**  | Length > 100 cm | Cord entanglement around fetal parts (e.g., nuchal cord), true knot formation, cord prolapse, and fetal anomalies.                                                       |

##### 2. Abnormalities of Insertion

> [!warning] Diagram Alert
> different types of umbilical cord insertions including normal central, marginal battledore, and velamentous insertion

- **Battledore placenta (Marginal Insertion):** The umbilical cord attaches to the margin/edge of the placenta rather than the center.
- **Velamentous insertion**: The umbilical cord inserts into the fetal membranes rather than directly into the placental disc. The vessels branch and are supported only by the membranes before reaching the placenta.
  - **Complication:** If these exposed fetal vessels run across the internal cervical os, it gives rise to **[[Indeterminate Bleeding and Vasa Previa#Vasa Previa|vasa previa]]**, which can easily rupture upon rupture of membranes, leading to rapid fetal exsanguination and high fetal mortality.
##### 3. Vascular Anomalies
- **Single umbilical artery (SUA):** The most common vascular anomaly of the cord. The absence of one umbilical artery is often associated with other fetal anomalies (such as gastrointestinal, genitourinary, and cardiac defects) and aneuploidy.
##### 4. Knots and Strictures
- **True knots:** Formed by the fetus moving through a loop of cord. If pulled tight, these can completely occlude fetal circulation, leading to severe impairment or fetal death.
- **False knots:** These are simply focal redundancies of a blood vessel or collections of Wharton's jelly that protrude from the cord surface. They have no clinical significance.
- **Cord stricture:** A focal narrowing of the cord's diameter (often near the fetal insertion) characterized by an absence of Wharton's jelly and stenosis of the vessels. It often leads to fetal demise.
#### Clinical Significance During Delivery
- **Cord Clamping:**
  - **Delayed Clamping:** Delaying clamping for 1 to 3 minutes allows the transfer of 80–100 mL of blood from the placenta to the neonate. This is highly beneficial in term infants as it increases iron stores and reduces the risk of neonatal anemia.
  - **Immediate Clamping:** Recommended in cases involving a preterm or low birth weight baby (to avoid hypervolemia and cardiac overload), an asphyxiated baby requiring immediate resuscitation, Rh isoimmunization (to minimize antibody transfer from mother to baby), or maternal diabetes.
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
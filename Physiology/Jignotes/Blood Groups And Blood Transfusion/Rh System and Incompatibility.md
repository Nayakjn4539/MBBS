---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 447
---
# Rh System and Incompatibility

### **Rh System**

The **Rh blood group system** is the second most important blood group system in [[Transfusion#Transfusion Medicine|transfusion medicine]] after the [[ABO Blood Group System|ABO system]]. It was first described in Rhesus monkeys in 1940 by Landsteiner and Weiner, hence the name "Rh". 

#### **Rh Antigens**
* There are six primary antigens in the Rh system: **C, D, E, c, d, and e**.
* Out of these six, the immunologically most active and clinically significant is the **D antigen**.
* Based on the presence or absence of the D antigen on the red cell membrane, individuals are classified into two groups:
  1. **Rh positive (Rh+):** D antigen is present.
  2. **Rh negative (Rh-):** D antigen is absent.

#### **Rh Antibodies**
* Unlike the ABO system, there are **no naturally occurring antibodies** against Rh antigens in the plasma.
* An Rh negative person will only develop **anti-Rh antibodies** (specifically anti-D antibodies) if they are exposed to Rh positive red blood cells. This exposure usually occurs through:
  * Mismatched [[Cross Matching and Principles of Blood Transfusion|blood transfusion]].
  * Pregnancy involving an Rh positive fetus.

---

### **Rh Incompatibility**

Rh incompatibility occurs when an Rh negative individual is exposed to Rh positive blood, prompting their immune system to produce anti-D antibodies. While the first exposure usually only leads to sensitization, subsequent exposures can trigger a severe, delayed immune response where the formed antibodies attack and destroy the Rh positive red blood cells. 

#### **Comparison of ABO and Rh Systems**

| Feature | ABO System | Rh System |
| :--- | :--- | :--- |
| **Most Important Antigens** | A and B | D |
| **Naturally Occurring [[Antibodies]]** | Yes (e.g., Anti-A, Anti-B) | No (Requires prior sensitization) |
| **Type of [[Antibody]]** | Mostly IgM (Does not cross placenta easily) | Mostly IgG (Crosses the placenta) |
| **Transfusion Reaction** | Immediate, acute hemolysis | Delayed hemolysis (if previously sensitized) |

---

### **[[Erythroblastosis Fetalis]] (Hemolytic Disease of the Newborn)**

**Erythroblastosis fetalis** is a severe consequence of Rh incompatibility that occurs during pregnancy when an **Rh negative mother** bears an **Rh positive fetus**.

#### **Pathophysiology**

> [!warning] Diagram Alert
> Pathophysiology of Erythroblastosis Fetalis showing first pregnancy sensitization and second pregnancy hemolysis

1. **First Pregnancy:** 
   * An Rh negative mother carries an Rh positive fetus.
   * During delivery (or trauma/miscarriage), a small amount of fetal Rh positive blood enters the maternal circulation.
   * The mother's immune system recognizes the D antigen as foreign and forms **anti-Rh antibodies**.
   * *The first child usually escapes unharmed because the maternal antibody production takes time and occurs mostly after delivery.*
2. **Subsequent Pregnancies:**
   * If the mother carries another Rh positive fetus, her pre-formed anti-Rh antibodies (which are IgG) readily cross the placental barrier into the fetal circulation.
   * These antibodies bind to the fetal red blood cells and cause massive **hemolysis** (destruction of RBCs).

#### **Clinical Features and Complications**
* Severe **[[Definition and Classification of Anemia|anemia]]** due to rapid destruction of fetal [[Red Cells\|erythrocytes]].
* Massive release of [[bilirubin]] due to hemolysis.
* **[[Pre-Hepatic Jaundice|Kernicterus]]:** Excess unconjugated bilirubin crosses the immature fetal [[Blood-Brain Barrier\|blood-brain barrier]], depositing in the [[basal ganglia]] and causing severe neurological damage or death.
* Enlargement of the fetal liver and [[spleen]] as they attempt to ramp up extramedullary hematopoiesis to replace the destroyed red cells.

*Mnemonic for Erythroblastosis Fetalis Pathophysiology:*
**"SAD MAB"**
**S**ensitization (1st delivery)
**A**ntibodies (anti-D formed by mother)
**D**estruction (2nd pregnancy hemolysis)
**M**acrophages (destroy tagged RBCs)
**A**nemia & Jaundice
**B**rain damage (Kernicterus)

#### **Prevention and Treatment**

**1. Prevention:**
* Administration of passive immunization with **anti-D antibody** (often known commercially as RhoGAM) to the Rh negative mother.
* It is given prophylactically at 28 weeks of gestation and within 72 hours after the delivery of an Rh positive baby. 
* The injected antibodies bind to and mask any fetal Rh antigens that entered the maternal blood, preventing the mother's immune system from becoming sensitized.

**2. Treatment (For the affected infant):**
* **[[Neonatal Jaundice#Exchange Transfusion|Exchange transfusion]]:** This is the cornerstone of treatment for a severely affected newborn. It involves gradually replacing the infant's blood with Rh negative blood, which removes the circulating maternal antibodies, lowers the dangerous bilirubin levels, and restores the red cell mass.
* [[Phototherapy]] may also be used to help break down excess unconjugated bilirubin and prevent Kernicterus.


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

---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 108
---

# Delayed Cord Clamping

### Delayed Cord Clamping (DCC)

**Delayed cord clamping** is a critical, evidence-based intervention performed during the transition of the newborn from intrauterine to extrauterine life. It involves delaying the clamping and cutting of the umbilical cord following delivery to allow for a continuous physiological transfer of blood from the placenta to the newborn. 

#### Timing and Technique
*   **Optimal Timing:** The umbilical cord should be clamped between **30 to 60 seconds** after birth in both term neonates and preterm neonates. Some guidelines extend this window, recommending clamping after **2 minutes** to maximize the transfer of additional blood from the mother to the baby.
*   **Procedure:** The umbilical cord is clamped approximately **2–3 cm away** from the abdomen. This can be done using a sterile plastic clamp, a clean thread, or a sterile rubber band.

> [!warning] Diagram Alert
> flowchart showing the decision making process for delayed cord clamping based on the need for neonatal resuscitation

#### Indications and Contraindications
The decision to perform delayed cord clamping heavily depends on the immediate postnatal condition of the newborn.

*   **Indications:** It is highly recommended for all vigorous and stable term neonates and preterm neonates who do not require immediate medical assistance or neonatal resuscitation.
*   **Contraindications:** There is insufficient evidence to recommend delayed cord clamping in neonates who are asphyxiated or severely depressed at birth. If the newborn is not breathing, is flaccid, or requires immediate [[positive pressure ventilation]], the umbilical cord must be clamped and cut immediately to initiate neonatal resuscitation without delay.

#### Clinical Benefits
The primary physiological mechanism behind the benefits of delayed cord clamping is the facilitation of a placental transfusion, which significantly increases the newborn's red cell mass and total [[Blood Volume Measurement|blood volume]].

| Neonatal Group | Major Clinical Benefits |
| :--- | :--- |
| **Term neonates** | - Improves overall [[hemoglobin]] levels and boosts neonatal iron stores.<br>- Significantly reduces the incidence of clinical [[Definition and Classification of Anemia\|anemia]] later in infancy (specifically at 2 to 6 months of age). |
| **Preterm neonates** | - Associated with a marked reduction in the risk of intraventricular hemorrhage (IVH).<br>- Decreases overall anemia of prematurity and the subsequent need for blood transfusions.<br>- Considered a proven strategy in the prevention of preterm brain injury. |

#### Potential Complications
While highly beneficial, the excessive transfer of blood can sometimes lead to adverse hematological effects:
*   **[[Polycythemia]]:** An abnormally high hematocrit and red blood cell count can occur secondary to an excessive placental transfusion following delayed clamping. 
*   **[[Lymphoplasmacytic Lymphoma#Hyperviscosity Syndrome|Hyperviscosity syndrome]]:** The resulting polycythemia increases blood viscosity, which can impair microcirculation and organ perfusion.
*   **[[Neonatal jaundice]]:** The increased breakdown of a larger red cell mass can elevate bilirubin levels, potentially increasing the risk of [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]].

***

**Mnemonic to remember the benefits of Delayed Cord Clamping:**
Think of the word **"CORD"**:
*   **C**irculating volume increased (via placental transfusion)
*   **O**ptimized iron stores for the first 6 months
*   **R**educes intraventricular hemorrhage in preemies
*   **D**ecreases the risk of infantile anemia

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 832
---

# Femoral Artery

### Femoral Artery: Lower Limb Circulation

The femoral artery is the chief artery of the lower limb, responsible for supplying oxygenated blood to the tissues of the thigh and contributing to the anastomotic networks around the hip and knee joints. 

#### Origin and Termination
*   **Origin:** It is the direct continuation of the [[external iliac artery]]. It begins immediately behind the inguinal ligament at the midinguinal point (midway between the anterior superior iliac spine and the pubic symphysis).
*   **Termination:** The artery ends at the junction of the middle and lower thirds of the thigh by passing through the adductor hiatus (a tendinous opening in the adductor magnus muscle), where it continues as the [[popliteal artery]].

#### Course and Surface Marking
*   **Course:** The artery passes downwards and medially. It first courses through the [[femoral triangle]] in the upper third of the thigh, then enters the [[adductor canal]] (Hunter's canal or subsartorial canal) in the middle third of the thigh.
*   **Surface Marking:** It corresponds to the upper two-thirds of a line joining the midinguinal point to the adductor tubercle. To mark this accurately, the thigh should be slightly flexed, abducted, and laterally rotated. 

#### Anatomical Relations
The relations of the femoral artery change as it travels distally through the thigh.

**1. In the Femoral Triangle**
*   **Anterior:** Skin, superficial fascia, deep fascia (fascia lata), and the anterior wall of the femoral sheath.
*   **Posterior:** Psoas major, pectineus, and adductor longus muscles, separated from the artery by the posterior wall of the femoral sheath.
*   **Lateral:** Femoral nerve (lies outside the femoral sheath).
*   **Medial:** Femoral vein. *Note:* The vein lies medial to the artery at the upper end of the triangle, moves posterior to it in the middle, and becomes lateral to it at the lower end.

**2. In the Adductor Canal**
*   **Anterior/Anteromedial (Roof):** Sartorius muscle and the strong subsartorial fascia.
*   **Posterior (Floor):** Adductor longus and adductor magnus muscles.
*   **Lateral:** Vastus medialis muscle.
*   **Accompanying Nerves/Veins:** The saphenous nerve crosses the artery anteriorly from the lateral to the medial side. The femoral vein lies posterior to the artery in the upper part of the canal and lateral to it in the lower part. The nerve to the vastus medialis runs lateral to the artery.

#### Branches of the Femoral Artery
The femoral artery gives off three superficial branches and three deep branches in the femoral triangle, followed by additional branches in the adductor canal. 

| Branch Type | Name of Artery | Area of Distribution |
| :--- | :--- | :--- |
| **Superficial** | **Superficial external pudendal** | Supplies the skin of the external genitalia. |
| **Superficial** | **Superficial epigastric** | Ascends to supply the skin of the anterior abdominal wall over the epigastric region. |
| **Superficial** | **Superficial circumflex iliac** | Runs laterally to supply the skin and fascia over the iliac crest. |
| **Deep** | **[[profunda femoris artery]]** | The largest branch. It descends posterior to the femoral vessels and gives off circumflex and perforating branches to supply all muscle compartments of the thigh. |
| **Deep** | **Deep external pudendal** | Passes medially to supply deeper structures in the perineal region. |
| **Deep** | **Muscular branches** | Multiple branches supplying adjacent muscles of the thigh. |
| **Adductor Canal** | **Descending genicular artery** | Arises just before the adductor hiatus; supplies the knee joint and participates in the genicular anastomosis. |

#### Clinical Anatomy
*   **Femoral Pulse Palpation:** The strong pulse of the femoral artery can be easily palpated just inferior to the inguinal ligament at the midinguinal point. This is a critical landmark in clinical examinations.
*   **Arterial Catheterization:** Because it is large and superficially located in the groin, the femoral artery is frequently accessed for catheter insertion (e.g., during coronary angiography or angioplasty) to thread catheters up into the aorta and heart. 
*   **Bleeding Control:** Severe lower limb hemorrhage can be controlled by applying firm pressure directly over the midinguinal point, compressing the femoral artery against the underlying head of the femur or superior pubic ramus.
*   **Embalming:** The femoral artery is commonly used by morticians to infuse embalming fluids to preserve a cadaver.
*   **Hunter's Operation:** Historically, popliteal aneurysms were treated by ligating the femoral artery within the adductor (Hunter's) canal to reduce distal blood flow while preserving collateral circulation.

#### Mnemonics
*   **To remember the contents of the Femoral Triangle (from Lateral to Medial):**
    **NAVEL**
    *   **N**erve (Femoral nerve)
    *   **A**rtery (Femoral artery)
    *   **V**ein (Femoral vein)
    *   **E**mpty space (Femoral canal)
    *   **L**ymphatics (Deep inguinal lymph nodes/Node of Cloquet)

*   **To remember the branches of the Femoral Artery:** 
    **S**mart **S**tudents **S**hould **P**ractice **D**oing **M**edicine **D**aily
    *   **S**uperficial external pudendal
    *   **S**uperficial epigastric
    *   **S**uperficial circumflex iliac
    *   **P**rofunda femoris
    *   **D**eep external pudendal
    *   **M**uscular branches
    *   **D**escending genicular

> [!warning] Diagram Alert
> flowchart and spatial relation drawing showing the course, relations, and branches of the femoral artery within the femoral triangle and adductor canal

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

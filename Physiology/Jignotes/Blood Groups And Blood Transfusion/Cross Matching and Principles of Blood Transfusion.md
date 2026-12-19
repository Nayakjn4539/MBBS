---
status: pending
tags: []
subject: Physiology
topic: Blood Groups And Blood Transfusion
up: 449
---

# Cross Matching and Principles of Blood Transfusion

### Principles of Blood Transfusion
The core physiological basis of [[blood grouping]] and safe blood transfusion is governed by Landsteiner's law.
*   **Landsteiner's law**: If a specific blood group antigen is present on the surface of the red blood cell, the corresponding [[antibody]] must be absent in the plasma. Conversely, if the [[antigen]] is absent on the red blood cell, the corresponding antibody may or may not be present in the plasma.
*   The two most immunologically active and medically important classification systems are the [[ABO Blood Group System|ABO system]] and the Rh system.
*   **Universal Donor**: Individuals with blood group O negative are considered universal donors because their red blood cells completely lack A antigen, B antigen, and D antigen (Rh factor). Therefore, these cells do not trigger an agglutination reaction when transfused into any recipient.
*   **Universal Recipient**: Individuals with blood group AB positive are considered universal recipients because their plasma naturally lacks anti-A antibodies, anti-B antibodies, and anti-Rh antibodies. Thus, they do not mount a severe immune response against transfused donor red cells.

### Cross-Matching
Before any blood transfusion, rigorous cross-matching must be performed to prevent life-threatening hemolytic transfusion reactions. Even with the theoretical safety of universal donors and recipients, minor blood group systems can still provoke severe blood incompatibility.

> [!warning] Diagram Alert
> flowchart detailing the mixture steps for major and minor cross matching between donor and recipient blood components

| Type of Cross-Match | Components Mixed | Physiological Purpose |
| :--- | :--- | :--- |
| **Major Cross-Matching** | Donor red cells + Recipient plasma | Checks if the recipient's plasma antibodies will attack and agglutinate the donor's red blood cells. This is the most critical and primary compatibility test before a transfusion. |
| **Minor Cross-Matching** | Donor plasma + Recipient red cells | Checks if the donor's plasma antibodies will attack the recipient's red blood cells. This is comparatively less critical as the donor's plasma is significantly diluted upon entering the recipient's bloodstream. |

### Indications for Blood Transfusion
*   **Acute Hemorrhage**: To immediately restore [[Blood Volume Measurement|blood volume]] following trauma or severe bleeding.
*   **[[Definition and Classification of Anemia|Anemia]]**: Especially in severe or chronic forms like [[thalassemia]] and [[sickle cell disease]], where multiple transfusions of packed red cells are required to improve hemoglobin content and inhibit defective [[erythropoiesis]].
*   **[[Burns]]**: Used to acutely replace lost [[plasma proteins]]; primarily treated using plasma or colloids, and packed red cells if concurrent anemia is severe.
*   **Surgical Procedures**: Routinely administered during major surgeries where extensive blood loss (greater than 500 ml) is expected.
*   **[[Haematological Disorders in Pregnancy#Coagulation Disorders|Coagulation Disorders]]**: Transfusion of [[Blood|fresh frozen plasma]] or specific [[clotting factors]] to arrest bleeding.

### Procedure and Donor Selection
A safe and compatible blood transfusion requires the meticulous identification of a healthy donor.
*   **Age and Health**: The donor should be voluntarily willing, healthy, and ideally between 18 and 60 years of age.
*   **Hemoglobin Status**: The minimum acceptable hemoglobin concentration is 12 g/dL for female donors and 13 g/dL for male donors.
*   **Screening**: Donated blood must be rigorously screened for transfusion-transmissible diseases such as [[AIDS]] ([[HIV  AIDS|HIV]]), hepatitis, [[malaria]], and [[syphilis]].
*   **Collection**: Usually, up to 350 ml of whole blood is collected from the antecubital vein over 7 to 10 minutes.
*   **Storage**: The collected blood is mixed with 50 to 70 ml of an anticoagulant (such as disodium hydrogen citrate) and stored in a blood bank at 4Â°C. It should ideally be used within 2 weeks; storing blood beyond 3 weeks significantly increases the risk of gross hemolysis.

### Hazards and Complications of Blood Transfusion

> **Mnemonic for Transfusion Complications: IMPACT**
> **I**nfections transmitted (hepatitis, HIV)
> **M**ismatch (hemolytic reaction)
> **P**otassium excess ([[hyperkalemia]])
> **A**llergic and Anaphylactic reactions
> **C**irculatory overload
> **T**emperature (febrile reaction) & [[Thrombophlebitis]]

*   **Hemolytic Transfusion Reaction**: The most dangerous complication, caused by [[Hemolytic Disease of the Newborn|ABO incompatibility]] where recipient antibodies violently attack and clump donor red cells. This leads to [[Pre-Hepatic Jaundice|intravascular hemolysis]], releasing free [[hemoglobin]] into the plasma. Clinical signs range from mild [[jaundice]] to severe renal tubular damage, anuria, and potentially death.
*   **Transmission of Diseases**: Risk of passing on severe viral infections and parasitic infections like hepatitis, malaria, HIV, and syphilis.
*   **Allergic Reactions**: Often due to foreign plasma proteins, presenting with itching, erythema, nausea, vomiting, and occasionally severe anaphylactic shock.
*   **Febrile Reaction**: Characterized by a sudden feeling of cold, rigor, and a spike in body temperature, primarily resulting from the presence of [[pyrogens]] in the transfusion apparatus.
*   **Circulatory Overload**: Occurs during [[Bllod transfusion#Massive Transfusion|massive transfusion]] (typically defined as more than 10 units in 24 hours or exchanging the total blood volume), severely stressing the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]].
*   **Hyperkalemia**: Stored red blood cells slowly leak potassium ions over time due to reduced cellular metabolism. Rapid, massive infusion of old blood can cause extreme hyperkalemia, eventually leading to [[cardiac arrest]] in diastole.
*   **[[Air Embolism]]**: A faulty setup can allow air to enter the venous circulation, which may lodge in the outlet of the right ventricle and abruptly block blood flow to the [[Anantomical development of lungs|lungs]].
*   **Thrombophlebitis**: Localized inflammation of the vein at the transfusion site, frequently seen in patients requiring repeated transfusions.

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

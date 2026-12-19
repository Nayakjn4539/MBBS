---
status: pending
tags: []
subject: Pharmacology
topic: Coagulation
up: 674
---

# Antihemophillic Doctor

### [[Hemophilia]] and Antihemophilic Factor Management

**Overview of Hemophilia**
*   Hemophilia is an inherited bleeding disorder characterized by a deficiency or dysfunction of specific blood coagulation factors.
*   **[[Hemophilia A]]** (Classic Hemophilia) is caused by a deficiency of **[[Coagulation Cascade)|Factor VIII]]**, which is also widely known as **Antihemophilic factor** or **Antihaemophilic globulin**. 
*   **[[Hemophilia B]]** (Christmas disease) is caused by a deficiency of **Factor IX**.
*   Because these factors are crucial components of the intrinsic pathway of the coagulation cascade, their absence leads to prolonged bleeding, hemarthrosis (joint bleeding), and severe hemorrhage from minor trauma.

> [!warning] Diagram Alert
> flowchart showing the intrinsic and extrinsic pathways of the blood coagulation cascade highlighting the central role of factor VIII and factor IX in the amplification phase

### Pharmacological Management

**1. [[Desmopressin]] (DDAVP)**
*   **Mechanism of Action:** Desmopressin is a synthetic arginine analogue of [[Antidiuretic Hormone\|vasopressin]]. It acts selectively on V2 receptors located on [[Mechanisms maintining Fluidity of Blood|endothelial cells]] to stimulate the release of stored **Factor VIII** and **[[Platelets\|von Willebrand factor]]** into the bloodstream. 
*   **Clinical Utility:** It is the drug of choice for mild Hemophilia A and [[von Willebrand disease]]. It temporarily increases circulating levels of blood clotting factor VIII, making it useful before minor surgical procedures. 
*   **Administration:** It can be administered via intravenous infusion, subcutaneous injection, or intranasal spray.

**2. Antifibrinolytic Agents**
*   **Examples:** **[[Tranexamic acid]]**, **Epsilon-aminocaproic acid**.
*   **Mechanism of Action:** These drugs competitively inhibit the activation of plasminogen into Fibrinolytics. By blocking plasmin, they prevent the breakdown of existing fibrin clots (a process called [[fibrinolysis]]).
*   **Clinical Utility:** Used as an adjunct therapy in hemophilia, particularly for managing mucosal bleeding, such as after dental extractions or for [[Vitamin K|epistaxis]].

**3. Factor Replacement Therapy**
*   **Mechanism:** Direct intravenous administration of the missing coagulation factor. 
*   **Source:** Modern treatments predominantly utilize **Recombinant Factor VIII** or **Recombinant Factor IX** produced via [[recombinant DNA technology]]. This eliminates the risk of transmitting blood-borne viral infections (like [[HIV  AIDS|HIV]] or [[Hepatitis C]]) that were historically associated with plasma-derived [[clotting factors]].
*   **Clinical Utility:** The mainstay of treatment for moderate to severe hemophilia, used both for acute bleeding episodes and as regular [[Mycobacterium Tuberculosis#Prophylaxis|prophylaxis]] to prevent joint damage.

**4. [[Gene therapy and application of genetics in medicine|Gene Therapy]]**
*   **Concept:** An emerging and potentially curative approach that involves introducing a functional copy of the **Factor VIII gene** or **Factor IX gene** into the patient's cells. 
*   **Mechanism:** Typically utilizes viral vectors (like adeno-associated virus) to target the liver, enabling the patient's own body to achieve continuous, endogenous production of the missing clotting factor.

### Summary of Drugs for Bleeding Disorders

| Drug Class | Key Example | Mechanism of Action | Primary Indication |
| :--- | :--- | :--- | :--- |
| **Factor Replacement** | Recombinant Factor VIII | Directly replaces missing Antihemophilic factor | Moderate to severe Hemophilia A |
| **Vasopressin Analogues** | Desmopressin | Induces release of stored Factor VIII and von Willebrand factor | Mild Hemophilia A |
| **[[Antifibrinolytics]]** | Tranexamic acid | Prevents clot lysis by inhibiting plasminogen activation | Adjunct for mucosal bleeding in hemophilia |

***

**Mnemonic to remember Hemophilia Treatments:**
To easily recall the pharmacological management for a bleeder, just remember: 
**"Hemophiliacs Demand To Clot"**
*   **H**emophilia 
*   **D**esmopressin (DDAVP)
*   **T**ranexamic acid (Antifibrinolytics)
*   **C**lotting factor replacement (Recombinant Factor VIII)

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

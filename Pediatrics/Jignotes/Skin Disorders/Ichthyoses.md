---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 499
---

# Ichthyoses

**Definition**: Ichthyoses are a heterogeneous group of genodermatoses (inherited single-gene cutaneous disorders) characterized by abnormal keratinization, resulting in marked scaling and dryness of the skin that resembles fish scales. The severity ranges from mild dryness to severe, incapacitating scaling. 

---

### **Classification and Clinical Features**

Based on inheritance patterns, specific gene/enzyme defects, and clinical manifestations, ichthyoses are classified into several variants. 

| Feature | Ichthyosis vulgaris | X-linked ichthyosis | [[Ichthyoses#Lamellar Ichthyosis\|Lamellar ichthyosis]] | Congenital ichthyosiform erythroderma | Epidermolytic ichthyosis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Inheritance** | Autosomal dominant | X-linked recessive | Autosomal recessive | Autosomal recessive | Autosomal recessive* |
| **Gene / Enzyme Defect** | Reduced or absent filaggrin | Deficiency of steroid sulfatase | Defect/deficiency of transglutaminase | Mutation of ABCA12, ALOX12B | Keratin 1 and 10 defect |
| **Age of Onset** | 3–12 months | Birth | Birth | Birth | Birth |
| **Clinical Morphology** | Fine, light-colored scales | Large dark brown adherent scales | Large plate-like scales | Diffuse erythema with fine scales | Generalized erythema with blistering at birth. Followed by brown, warty, broad linear plaques. Scales may fall off leaving skip areas |
| **Sites of Predilection** | Extensors of limbs; major flexures always spared; face usually spared | Generalized involvement; encroachment of flexures; palms and soles spared | Generalized involvement; accentuation on lower limbs and flexures | Generalized erythema and scaling | Generalized involvement; accentuation in flexures |
| **Associated Features** | Hyperlinear palms and soles; keratosis pilaris; atopic diathesis | Corneal opacities; [[cryptorchidism]] | Ectropion and eclabium; crumpled ears; [[palmoplantar keratoderma]] | Palmoplantar keratoderma less frequent | Palmoplantar keratoderma in >60% |

*(Note: Inheritance data is represented strictly as per the referenced pediatric source table, where Epidermolytic ichthyosis is listed under Autosomal recessive)*.

---

### **Special Presentation: Collodion Baby**

Some forms of ichthyosis, particularly lamellar ichthyosis and congenital ichthyosiform erythroderma (and occasionally X-linked ichthyosis), can initially present at birth as a **[[Collodion baby]]**.

*   **Clinical Presentation:** The neonate is born completely covered with a shiny (lacquer-like), taut, adherent membrane encasing the whole body, which results in the obliteration of normal skin markings.
*   **Associated Physical Signs:** Ectropion (outward turning of the eyelids), eclabium (outward turning of the lips), flattening of the nose and ears, and sausage-shaped swelling of the digits are common features.
*   **Disease Course:** Over the first 1–2 weeks of life, the collodion membrane desiccates and is gradually shed, revealing the underlying [[ichthyosis]] phenotype or, sometimes, normal skin. 
*   **Complications:** These neonates are highly vulnerable and at risk for:
    *   Thermoinstability
    *   Hypernatremic dehydration
    *   Skin infections
    *   Pneumonia and sepsis
*   **Management of the Collodion Baby:** 
    *   Manage in a controlled, humidified environment (e.g., incubator).
    *   Carefully monitor for fluid and electrolyte imbalances.
    *   **Skin care:** Frequent application of [[emollients]].
    *   **Eye care** is paramount to prevent damage from ectropion.
    *   Oral acitretin is often needed in severe cases.

---

### **General Treatment of Ichthyoses**

While there is no definitive cure for the underlying genetic defects in ichthyoses, treatment focuses on symptom control and making the patient comfortable.

*   **Skin Hydration and Lubrication:** Immersing in water (hydration) followed immediately by the application of emollients (like petroleum jelly) or urea-containing creams/lotions.
*   **Keratolytic Agents:** Agents such as hydroxy acids and propylene glycol are used when scaly lesions are moderately severe.
*   **Systemic Therapy:** Oral acitretin (a systemic retinoid) is utilized in severe cases of congenital ichthyosiform erythroderma, lamellar ichthyosis, and epidermolytic ichthyosis. 
*   **Management of Complications:** A short course of topical [[Topical and Systemic Corticosteroids|corticosteroids]] and antibiotic combinations can be applied if the skin becomes eczematized or shows signs of secondary bacterial infection.

> [!warning] Diagram Alert
> flowchart showing the clinical approach and differentiation between the various types of ichthyoses based on age of onset, scale morphology, and flexural involvement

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

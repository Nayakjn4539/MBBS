---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 95
---
# Vitamin B5

### Vitamin B5 (Pantothenic Acid)

Vitamin B5, also known as [[pantothenic acid]], is a water-soluble vitamin belonging to the [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]] group. The name is derived from the Greek word *pantos*, meaning "everywhere," reflecting its ubiquitous presence in a wide variety of foods. 

#### Physiological Functions
Pantothenic acid is a vital component of two major active coenzymes in the body:
*   **Coenzyme A (CoA):** Essential for the oxidative metabolism of [[carbohydrates]], [[Protein|proteins]], and [[fatty acids]] within the [[citric acid cycle]] (Krebs cycle). 
*   **Acyl carrier protein (ACP):** Crucial for [[Lipogenesis|fatty acid synthesis]].

> [!warning] Diagram Alert
> Flowchart showing the incorporation of Vitamin B5 into Coenzyme A and its downstream role in the citric acid cycle and fatty acid synthesis

#### Dietary Sources
Because it is so widely distributed in nature, pantothenic acid is present in virtually all naturally occurring foods. Major sources include:
*   Animal meats (especially organ meats)
*   Dairy products
*   Whole grains and legumes

#### Daily Requirements
The recommended daily intake for children is structured by age group:
| Age Group | Suggested Daily Intake |
| :--- | :--- |
| **Infants** | 2-3 mg/day |
| **Children** | 3-5 mg/day |

#### Deficiency 
Due to its widespread availability in normal diets, spontaneous or isolated human deficiency of vitamin B5 is extremely rare and has practically never been described on its own. 
*   When a dietary deficiency does occur in humans, it is almost always associated with other multiple micronutrient deficiencies (especially other B-complex vitamins).

**Clinical Features of Deficiency**
If induced or occurring in severe malnutrition, the deficiency presents with:
1.  **Neurological:** Burning feet syndrome (severe tingling and pain in the feet), insomnia.
2.  **Gastrointestinal:** Non-specific [[Inflammatory Bowel disease#Gastrointestinal Symptoms|gastrointestinal symptoms]] (e.g., nausea, vomiting, abdominal cramps).

***

**Mnemonic to remember Vitamin B5 features:**
Think of the **5 B's** for **B5**:
*   **B**iquitous (ubiquitous - found everywhere in foods)
*   **B**uilds Coenzyme A
*   **B**urning feet syndrome (hallmark deficiency sign)
*   **B**ad sleep (insomnia)
*   **B**elly aches (GI symptoms)

***

***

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

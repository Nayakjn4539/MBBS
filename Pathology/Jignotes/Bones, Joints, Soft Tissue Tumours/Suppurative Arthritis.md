---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 975
---

# Suppurative Arthritis

**Suppurative arthritis**, also known as **[[septic arthritis]]** or **acute bacterial arthritis**, is a severe, rapidly progressing infective inflammation of the joint space. It is considered a medical emergency because, if left untreated, the acute bacterial inflammation can destroy the joint within a few days.

#### **Etiopathogenesis**
*   **Common Pathogens:** A variety of organisms can cause the disease, but the most frequent causative pathogens are **staphylococci** and **streptococci**.
*   **Special Pathogens:** **Gonococcal arthritis** is a notable bacterial variant, though its diagnostic sensitivity to standard bacterial culture is low.
*   **Routes of Infection:**
    *   **Hematogenous spread**: The most common route; the joint is seeded by bacteria disseminating through the blood from a distant site (e.g., secondary to [[pneumonia]] or bacteremia).
    *   **Contiguous spread**: Can occur as a direct complication of adjacent **osteomyelitis** extending into the joint space.

*(Note: The following specific joint distribution and classic clinical signs are not explicitly detailed in the provided sources and should be independently verified: Typically, suppurative arthritis manifests with an acute onset of fever, severe joint pain, swelling, warmth, and restricted range of motion, most commonly affecting large weight-bearing joints like the knee or hip, with the purulent exudate causing rapid cartilage degradation.)*

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of suppurative arthritis from bacterial seeding (hematogenous vs. contiguous) to articular cartilage destruction and systemic spread

#### **Laboratory Diagnosis & Synovial Fluid Analysis**
Early diagnosis is absolutely critical to prevent permanent damage. **Arthrocentesis** (joint fluid aspiration) must be performed *before* the administration of **antibiotics** to maximize the yield of isolating the offending pathogen.

| Parameter | Findings in Suppurative Arthritis |
| :--- | :--- |
| **Gross Appearance** | The synovial fluid loses its normal colorless/pale yellow appearance and becomes yellow, green, or brown, depending on the specific chromogen produced by the infecting organism. |
| **Viscosity** | Decreased. Normal synovial fluid is highly viscous and forms a long string, but active [[inflammation]] degrades this property. |
| **Gram Stain** | A direct smear on freshly obtained synovial fluid will detect the causative organism in approximately 50% of cases. |
| **Bacterial Culture** | The **gold standard** for definitive diagnosis, though it may yield false negatives in specific cases like gonococcal arthritis. |

#### **Complications**
If not rapidly and effectively managed, suppurative arthritis can lead to catastrophic outcomes:
1.  **Joint destruction**: Inflammatory exudates can cause irreversible destruction of the joint anatomy in a matter of days.
2.  **Hematogenous spread**: The localized joint infection can disseminate rapidly via the bloodstream to other organs.
3.  **Significant mortality**: Systemic spread can rapidly become fatal.

#### **Mnemonic**
To remember the key aspects of Septic/Suppurative Arthritis, use the mnemonic **"SEPTIC"**:
*   **S** - **Staphylococci** & **Streptococci** (most common pathogens)
*   **E** - **Emergency** (can destroy the joint in a few days)
*   **P** - **Purulent fluid** in the joint (yellow, green, or brown fluid)
*   **T** - **Tap** the joint (**arthrocentesis**) *before* giving antibiotics
*   **I** - **Infection** spreads via hematogenous route
*   **C** - **Culture** is the gold standard for diagnosis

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

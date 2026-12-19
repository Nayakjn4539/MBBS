---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 513
---

# Diaper dermatitis

### **Diaper Dermatitis (Napkin Dermatitis)**

#### **Etiology and Pathogenesis**
Diaper dermatitis (also known as napkin dermatitis) is the most common type of [[irritant contact dermatitis]] seen in infants. It is a localized inflammatory reaction of the skin caused by a combination of factors:
*   **Prolonged Contact:** Continuous exposure of the delicate infant skin to urine and feces.
*   **Chemical Irritation:** [[Ammonia]] is produced by the action of urea-splitting organisms present in the urine and feces, which raises the skin pH and causes chemical burns and maceration.
*   **Superinfection:** The damaged, moist skin barrier is highly susceptible to secondary colonization by fungal agents, most notably **[[Candida albicans]]**, or bacterial agents.
*   **Friction:** The physical rubbing of the diaper against the skin exacerbates the barrier breakdown.

#### **Clinical Features**
The clinical presentation depends largely on whether the rash is purely irritant-driven or if it has been secondarily infected. 

*   **Primary Irritant Diaper Dermatitis:**
    *   Initially presents as red and scaly skin, which rapidly progresses to a deeply erythematous rash with a characteristic **glistening or glazed appearance**.
    *   **Distribution:** Typically involves the convexities of the buttocks, perineum, lower abdomen, and upper thighs (areas in direct contact with the diaper).
    *   **Key Diagnostic Sign:** It characteristically **spares the depth of the skin folds** (flexures).
    *   **Symptoms:** The lesions are very painful. The infant is typically miserable, irritable, and cries excessively, particularly during nappy changes.
*   **Candidal Diaper Dermatitis (Superinfection):**
    *   Characterized by well-defined, weeping, or eroded lesions with a **scalloped border**.
    *   Features a collar of overhanging scales and characteristic **satellite pustules** (small red lesions spreading beyond the main rash margin).
    *   **Distribution:** Often begins in the perianal region and spreads outwards. *Unlike pure irritant dermatitis, candidal infections usually involve the skin folds*.

#### **Complications**
*   If left untreated or poorly managed, the continuous maceration and inflammation can progress to form painful, **punched-out ulcers and erosions**.
*   Severe secondary bacterial infections (e.g., by *Staphylococcus aureus* or *Streptococcus*) leading to [[impetigo]] or [[cellulitis]].

#### **Differential Diagnosis**

| Feature | Irritant Diaper Dermatitis | Candidal Diaper Dermatitis | [[Infantile Seborrheic Dermatitis]] |
| :--- | :--- | :--- | :--- |
| **Primary Defect** | Contact with urine/feces | Candida albicans infection | Overactive [[sebaceous glands]] / [[Malassezia Furfur\|Malassezia]] species |
| **Skin Folds (Flexures)** | **Spared** | **Involved** | **Involved** |
| **Characteristic Lesions** | Glazed, shiny erythema on convexities | Beefy red plaques, satellite pustules, scalloped borders | Yellowish, greasy scales and crusts |
| **Associated Findings** | Extreme pain upon wiping | May have concurrent oral thrush | Often accompanied by cradle cap (scalp scaling) |

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for an infant presenting with a rash in the diaper area, differentiating based on the involvement of skin folds and the presence of satellite lesions.

#### **Management and Prevention**
The treatment revolves around repairing the epidermal barrier, eliminating the offending irritants, and treating any underlying infections.

*Mnemonic for Diaper Dermatitis Management: Keep it **DRY***
*   **D** – **D**on't delay changes (change nappies as soon as soiled).
*   **R** – **R**inse cloth diapers in dilute lemon juice or vinegar (neutralizes alkaline ammonia).
*   **Y** – **Y**ield a barrier (apply thick [[emollients]] generously).

**1. General & Preventive Measures (First-Line):**
*   **Hygiene:** Change nappies as soon as they are soiled to minimize contact time with irritants.
*   **Diaper Choice:** Avoid the use of disposable, semi-absorbent, occlusive diapers when possible, as they trap moisture. If using washed cotton diapers, they should be rinsed in dilute lemon juice or vinegar to neutralize alkaline urinary products.
*   **Air Exposure:** Allow the diaper area to air dry as much as possible. Avoid excessive rubbing during cleaning; instead, gently pat the skin dry.

**2. Barrier Creams:**
*   Apply thick emollients at every nappy change to act as a physical barrier against urine and feces.
*   Commonly used agents include **zinc and castor oil cream** and **petrolatum jelly** (Vaseline).

**3. Pharmacological Therapy:**
*   **Mild to Moderate Inflammation:** A short course of low-potency **Corticosteroids** (e.g., 1% hydrocortisone cream) applied 2–3 times a day can rapidly reduce inflammation. *Avoid potent steroids in the diaper area due to the risk of absorption and skin atrophy under occlusion.*
*   **Fungal Infection:** If a candidal infection is suspected or confirmed, integrate a topical **anticandidal agent** / **antifungal agent** (e.g., [[clotrimazole]], [[miconazole]], [[ketoconazole]], or nystatin cream).
*   **Bacterial Infection:** If there is clinical suspicion of a superadded bacterial infection (e.g., oozing, yellow crusting), a topical **antibiotic ointment** (e.g., [[mupirocin]]) should be added to the regimen.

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

---
status: pending
tags: []
subject: Dermatology
topic: Acneiform Disorders
up: 193
---
# Acne Fulminans

### Overview
Acne fulminans is an extremely rare, acute, and severe variant of cystic acne. It presents with sudden onset and is characterized by highly inflammatory, suppurative cutaneous lesions accompanied by prominent systemic symptoms. 

### Epidemiology and Etiology
*   **Demographics:** It occurs primarily in teenage boys.
*   **Pathogenesis:** The exact cause remains unclear. However, it is hypothesized to be related to an underlying [[vasculitis]] that is somehow precipitated as a result of the pre-existing acne.
*   **Known Triggers:** The abuse of [[anabolic steroids]] (often seen in bodybuilders) has been explicitly documented to induce acne fulminans.

> [!warning] Diagram Alert
> Clinical presentation of acne fulminans showing highly inflammatory nodules and ragged ulcerations predominantly on the chest and back of a male patient

### Clinical Features
The clinical presentation is dramatic and can be divided into dermatological and systemic manifestations.

| Feature Category | Clinical Manifestations |
| :--- | :--- |
| **Cutaneous Findings** | - Highly inflammatory nodules and plaques.<br>- Swift suppurative degeneration that rapidly breaks down into ragged ulcerations.<br>- Primary distribution involves the chest and back.<br>- The face is typically much less severely involved compared to the trunk. |
| **Systemic Findings** | - Sudden onset of high [[fever]] and general malaise (the patient is acutely unwell).<br>- Musculoskeletal involvement including polyarthralgia (joint pain) and polymyalgia (muscle pain).<br>- In severe cases, destructive arthritis and [[Muscular Dystrophy\|myopathy]] can occur. |

### Laboratory and Radiographic Findings
*   **Hematology:** A marked polymorphonuclear leukocytosis (elevated white blood cell count predominantly of neutrophils) is a common and characteristic finding.
*   **Radiography:** Odd osteolytic lesions may be observed in the bony skeleton upon imaging.

### Associated Syndromes
Acne fulminans is a well-recognized cutaneous manifestation of **SAPHO syndrome**. This rare disorder encompasses a spectrum of inflammatory bone and skin conditions:
*   **S** – Synovitis
*   **A** – Acne (frequently acne fulminans or [[acne conglobata]])
*   **P** – Pustulosis (such as palmoplantar pustulosis)
*   **H** – Hyperostosis
*   **O** – Osteitis

### Management Insights
Therapeutic interventions must address both the severe cutaneous inflammation and the systemic toxicity:
*   **Systemic Therapy:** Successful management often involves systemic corticosteroids (e.g., prednisone) combined with agents like [[dapsone]].
*   **Biologics:** Tumor necrosis factor antagonists, particularly [[infliximab]], have shown great efficacy, especially in refractory cases or those associated with SAPHO syndrome.
*   **Retinoid Precautions:** If isotretinoin is utilized, it must be initiated cautiously at a very low dosage (e.g., 10 mg/day) and combined with prednisone for the first month. This combination prevents the severe disease flaring that retinoids can otherwise provoke in highly inflammatory acne.

### Mnemonic
To easily recall the classic presentation of this disorder, remember the acronym **FALCON**:
*   **F** - **Fever** (sudden onset, acute illness)
*   **A** - **Arthralgia** / **[[Arthritis]]**
*   **L** - **[[Leukocytosis]]** (polymorphonuclear)
*   **C** - **Chest** and back predominance (face is less severe)
*   **O** - **Osteolytic lesions** in the bones
*   **N** - **Nodules** exhibiting rapid suppurative ulceration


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

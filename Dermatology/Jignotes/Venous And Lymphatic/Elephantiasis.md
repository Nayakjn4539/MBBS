---
status: pending
tags: []
subject: Dermatology
topic: Venous And Lymphatic
up: 182
---

# Elephantiasis

### Elephantiasis Overview

Elephantiasis is the ultimate, severe manifestation of chronic [[lymphedema]] characterized by massive, long-standing, nonpitting edema and permanent hypertrophic fibrosis of the skin and subcutaneous tissues. It results from severe obstruction or destruction of the lymphatic channels. 

> [!warning] Diagram Alert
> Flowchart illustrating the progression from initial lymphatic obstruction/injury to recurrent bacterial lymphangitis, leading to chronic lymphedema, and ultimately terminating in hypertrophic fibrosis and elephantiasis.

### Etiology and Classification

The causes of elephantiasis vary significantly based on geographic location and underlying pathology:

*   **Filarial Elephantiasis**: The most prevalent worldwide cause of lymphedema and subsequent elephantiasis. It is caused by parasitic filariasis infection endemic to tropical regions.
*   **Elephantiasis Nostras Verrucosa**: A form of elephantiasis that develops in long-standing lymphedema characterized by a verrucous (wart-like) appearance of the affected extremity. 
    *   *Pathogenesis*: It is the end result of recurrent bouts of bacterial lymphangitis which leads to the obstruction of major lymphatic channels of the skin, ultimately causing permanent hypertrophic fibrosis.
    *   *Common Triggers*: In the United States, the most common cause of this secondary lymphedema is postsurgical.
*   **Genital Elephantiasis**: 
    *   *[[Lymphogranuloma venereum]] (LGV)*: Represents the third stage of this [[Chlamydia Trachomatis|chlamydia]]-induced sexually transmitted infection, where the lymphatic vessels are destroyed by the organism, leading to severe genital deformities.
    *   *Cutaneous schistosomal granulomas*: May cause pseudoelephantiasis of the scrotum, penis, or labia alongside phagedenic ulcerations.
*   **Podoconiosis**: A non-filarial, geochemical form of elephantiasis recognized as a neglected tropical disease, resulting from prolonged exposure of bare feet to irritant soils.

*Mnemonic for Major Causes of Elephantiasis/Severe Lymphedema:* **PLEA**
*   **P**ostsurgical (Most common in the US)
*   **L**ymphangitis (Recurrent bacterial infections causing elephantiasis nostras verrucosa)
*   **E**ndemic parasites/minerals (Filariasis, Podoconiosis)
*   **A**typical infections (Lymphogranuloma venereum, [[Schistosomiasis]])

### Clinical Features and Diagnosis

Patients typically present with gross enlargement of the affected limb or genitalia. 
*   **Skin Changes**: The skin becomes markedly thickened, indurated, and exhibits nonpitting edema. In elephantiasis nostras verrucosa, the skin surface develops a distinctive warty, cobblestone-like verrucous hyperplasia.
*   **Stemmer's sign**: A classic clinical finding in lower extremity lymphedema. It is positive when the skinfold at the base of the second toe is too thick to be pinched. 

#### Differential Diagnosis
Elephantiasis and chronic lymphedema must be distinguished from several other entities, including [[lymphangioma]], acquired lymphangiectasia, neoplasms, and lipedema.

**Table: Differentiating Lymphedema from Lipedema**

| Feature | Lymphedema / Elephantiasis Nostras Verrucosa | Lipedema |
| :--- | :--- | :--- |
| **Pathophysiology** | Excess [[lymph]] accumulation due to damaged/obstructed lymphatic channels | Bilateral, symmetric subcutaneous fat deposition |
| **Gender & Onset** | Affects both sexes; onset depends on underlying cause | Almost exclusively women; starts at puberty with gradual progression |
| **Foot Involvement** | Feet are usually involved | Feet are distinctly **spared** |
| **Stemmer's sign** | Positive (skinfold too thick to pinch) | Negative (normal skinfold) |
| **Skin Surface** | Verrucous changes develop over time | No verrucous changes |
| **Pain/Tenderness** | Usually painless unless acutely infected | Tenderness to pressure on the affected area |
| **Response to Compression**| Responsive to compression therapy | Does not respond to compression therapy |

*(Note: If clinical differentiation remains unclear, [[magnetic resonance imaging]] (MRI) can definitively separate the two entities).*

### Management Principles

Treatment is challenging once the disease reaches the stage of advanced fibrotic elephantiasis.
*   **Compression Therapy**: The cornerstone of managing chronic lymphedema to improve venous and lymphatic return and reduce edema.
*   **Infection Control**: Aggressive treatment and prophylactic management of recurrent bacterial lymphangitis are crucial to prevent further lymphatic destruction and progression to elephantiasis nostras verrucosa.
*   **Surgical Intervention**: Staged skin and subcutaneous excision may be considered for severe, debilitating lymphedema and elephantiasis that fail conservative measures.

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

---
status: pending
tags: []
subject: Dermatology
topic: Venous And Lymphatic
up: 181
---
# Lymphedema

### Etiology and Classification
Lymphedema is the swelling of soft tissues caused by the accumulation of an excess amount of [[lymph]]. Clinically, chronic lymphedema is characterized by long-standing, nonpitting edema. It can be classified into primary and secondary causes.

**Primary Lymphedema**
Typically involves inherent developmental abnormalities of the lymphatic system. 
*   Congenital lymphedema
*   Familial lymphedema
*   Idiopathic lymphedema

**Secondary Lymphedema**
Acquired damage or obstruction to previously normal lymphatic channels.
*   **Infections**: [[National Health Mission|Filariasis]] is the most prevalent worldwide cause of lymphedema. Other infectious causes include recurrent [[cellulitis]], lymphangitis, and cat scratch fever.
*   **Lymph Node Obstruction & Iatrogenic**: Post-surgical injury is the most common cause in the United States. Other obstructive causes include malignant infiltration and radiation injury.
*   **Metabolic**: [[Myxedema]].
*   **Morbid Obesity**: Can mechanically impair lymphatic return, leading to massive localized lymphedema. This often presents as a painless mass on the medial thigh with typical cutaneous changes.
*   **Factitial (Self-Induced)**: 
    *   **Factitial lymphedema** (also known as hysterical edema): Produced by deliberately wrapping an elastic bandage, cord, or clothing tightly around an extremity, holding it in a dependent and immobile state. 
    *   **Secretan syndrome** (or **l'oedème bleu**): A specific variant of factitial lymphedema caused by blunt trauma to the dorsum of the hand or forearm; often unilateral and accompanied by significant [[Hemorrhagic Disorders|purpura]]. 

### Differential Diagnosis: Lymphedema vs. Lipedema
It is crucial to distinguish lymphedema of the lower extremity from lipedema. Lipedema is a syndrome characterized by bilateral, symmetric lower extremity enlargement due to subcutaneous fat deposition. It predominantly affects women, starts at puberty, and progresses gradually. 

If the diagnosis cannot be confirmed clinically, [[magnetic resonance imaging]] ([[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]) can reliably separate the two entities.

| Feature | Lymphedema | Lipedema |
| :--- | :--- | :--- |
| **Foot Involvement** | Feet are usually involved. | Feet are conspicuously spared. |
| **Stemmer's sign** | **Positive** (The skinfold at the base of the second toe is too thick to pinch). | **Negative** (Skinfold can be pinched normally). |
| **Skin Surface Changes** | Verrucous changes often develop over time. | Verrucous changes do not occur. |
| **Pain and Tenderness** | Usually painless upon pressure. | Tenderness to pressure is frequently present. |
| **Response to Treatment** | Responds to compression therapy. | Does not respond to compression therapy. |

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for unilateral and bilateral lower extremity swelling, emphasizing Stemmer's sign and foot involvement to distinguish lymphedema from lipedema

### Complications
Long-standing, poorly controlled lymphedema makes the affected limb immunologically vulnerable and structurally altered, leading to severe local complications.

**Mnemonic to remember Lymphedema Complications:** **CUBES**
*   **C** - **Cellulitis**: Frequent secondary bacterial infections due to impaired local immunity.
*   **U** - **Ulceration**: Breakdown of the edematous skin.
*   **B** - **Bullous lymphedema**: Often misdiagnosed as an immunobullous disease; it typically occurs with poorly controlled edema related to [[heart failure]] and fluid overload. It heals effectively with compression therapy.
*   **E** - **Elephantiasis nostras verrucosa**: A chronic sequela where the skin develops a hyperkeratotic, cobblestone, or verrucous appearance due to prolonged lymphatic stasis.
*   **S** - **[[Angiosarcoma|Stewart-Treves syndrome]]**: The rare and aggressive development of lymphangiosarcoma within the chronically edematous limb.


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

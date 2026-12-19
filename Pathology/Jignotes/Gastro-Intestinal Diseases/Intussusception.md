---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 587
---

# Intussusception

**Definition and Mechanism**
Intussusception is a structural derangement of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] characterized by the telescoping of a proximal segment of the bowel (along with any associated lesion) into the immediately downstream or distal segment. This telescoping action is driven by normal peristaltic movement that catches an abnormality in the bowel wall and drags it forward, pulling the attached bowel segment along with it. This process subsequently produces an obstructing intussusception, leading to secondary luminal compromise.

> [!warning] Diagram Alert
> diagram illustrating the telescoping of a proximal bowel segment into a distal bowel segment, highlighting the mechanical obstruction and blood supply compromise

**Etiology and Pathogenesis**
The condition generally requires a structural abnormality, known as a "lead point," which gets propelled by peristalsis. 
*   **Gastrointestinal Neoplasms:** Both [[Ciliary body tumors#Benign Tumours|benign tumours]] and [[Disorders of Sweat glands#Malignant Tumours|malignant tumours]] within the gut can enlarge and act as a lead point, predisposing the patient to this condition. 
*   **[[Cystic Fibrosis]]:** In older individuals with cystic fibrosis, distal intestinal obstruction can occur and is sometimes associated with intussusception. In these patients, the lead point or obstructive nidus is often a palpable mass of meconium located in the right iliac fossa.

**Clinical Features and Complications**
*   **Intestinal Obstruction:** The primary pathological consequence is the physical blockage of the gastrointestinal lumen causing mechanical bowel obstruction.
*   **Abdominal Pain:** Patients may present with recurrent episodes of right lower quadrant pain, particularly seen in the context of cystic fibrosis.
*   **Palpable Mass:** A palpable mass (such as thickened meconium) may be felt clinically in the right iliac fossa.
*   **[[Upper GI bleeding|Gastrointestinal Bleeding]]:** It is recognized as one of the important intestinal diseases that can cause occult blood in stools due to mucosal ischemia and friction.

| Etiological Factor / Condition | Pathological Mechanism & Presentation |
| --- | --- |
| **Gastrointestinal Neoplasms** | Enlarge and get caught by peristaltic movement, pulling the affected segment into the downstream segment. |
| **Cystic Fibrosis** | A palpable mass of meconium acts as a lead point in the right iliac fossa causing recurrent right lower quadrant pain and intestinal obstruction. |

**Mnemonic for Clinical Features of Intussusception:**
**OPO**
*   **O**bstruction (Intestinal Obstruction)
*   **P**ain & Palpable mass (Right lower quadrant pain, palpable mass of meconium)
*   **O**ccult blood in stools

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

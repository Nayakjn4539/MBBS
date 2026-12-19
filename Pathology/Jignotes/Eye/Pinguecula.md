---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1081
---

# Pinguecula

*Note: The provided sources only mention "Pinguecula" in the index. Therefore, the following detailed medical notes are drawn from outside medical knowledge and you may want to independently verify this information.*

### **Pinguecula**

**Definition**
A pinguecula is a highly common, benign, non-neoplastic, degenerative lesion of the bulbar conjunctiva. It typically presents as a raised, yellowish-white tissue deposit located adjacent to the [[Limbus]] (the junction between the [[cornea]] and the [[sclera]]). 

**Aetiology and Risk Factors**
The condition arises from chronic environmental irritation and age-related tissue changes:
*   **[[Occupational Hazards|Ultraviolet radiation]] (UV exposure):** This is the single most significant risk factor. Chronic sun exposure leads to connective tissue alteration.
*   **Environmental irritants:** Chronic exposure to wind, dust, sand, and arid climates.
*   **Aging:** Frequently seen in middle-aged and elderly individuals as a part of the natural aging process of the conjunctiva.
*   **[[Dry eye syndrome]]:** May exacerbate the irritation and progression of the lesion.

**Pathogenesis**
The pathogenesis centers on the structural breakdown of the normal connective tissue of the eye due to environmental stress:
*   Chronic actinic damage (from UV rays) penetrates the conjunctiva and damages the stromal collagen.
*   This triggers a process known as **elastotic degeneration** (or solar elastosis), where normal collagen fibers degrade, become abnormally thickened, and are replaced by a dysfunctional, elastin-like material.

**Clinical Features**
*   **Appearance:** Presents as a small, yellowish-white, slightly raised nodular mass.
*   **Location:** Found bilaterally or unilaterally on the bulbar conjunctiva within the interpalpebral fissure. It frequently develops on the **nasal side** first, subsequently appearing on the temporal side.
*   **Corneal Sparing:** A pinguecula remains strictly confined to the conjunctiva and **does not** grow across the cornea.
*   **Symptoms:** Most patients are entirely asymptomatic. Occasionally, patients may experience a foreign body sensation, burning, tearing, or itching due to the nodule disrupting the normal distribution of the tear film.

> [!warning] Diagram Alert
> gross appearance of pinguecula showing a yellowish nodule on the nasal bulbar conjunctiva near the limbus

**Morphology and Histopathology**
*   **Gross Examination:** A focal, elevated, yellowish nodule located adjacent to the limbus.
*   **Microscopic Examination:**
    *   **Epithelium:** The overlying squamous epithelium may be thinned (atrophy) or may show secondary changes like [[hyperplasia]] or hyperkeratosis. 
    *   **Stroma:** The absolute histological hallmark is **elastotic degeneration** of the subepithelial stroma. The normal collagen is replaced by thick, fragmented, curled, and highly basophilic fibers. While these fibers stain positive with elastin stains, they are resistant to digestion by the enzyme elastase (unlike true elastin).
    *   **Inflammation:** A mild to moderate infiltrate of [[lymphocytes]] and plasma cells may be present.

**Complications**
*   **Pingueculitis:** An acute inflammation of the pinguecula itself, resulting in localized conjunctival injection (redness), swelling, and sharp discomfort. 
*   **Relationship to Pterygium:** While a pinguecula does not cross the cornea, the same chronic actinic damage can sometimes stimulate fibrovascular tissue to grow over the cornea, leading to the formation of a [[pterygium]].

**Differences between Pinguecula and Pterygium**

| Feature | Pinguecula | Pterygium |
| :--- | :--- | :--- |
| **Shape** | Yellowish-white nodule | Triangular, wing-shaped fibrovascular fold |
| **Growth Pattern** | Confined to the bulbar conjunctiva | Invades and crosses over the cornea |
| **Underlying Pathology** | Elastotic degeneration | Elastotic degeneration accompanied by fibrovascular proliferation |
| **Visual Impact** | No direct effect on visual acuity | Can induce [[astigmatism]] or obscure the visual axis |

*Mnemonic to remember the difference:*
**P**inguecula = **P**auses at the limbus (remains on the conjunctiva).
P**T**erygium = **T**respasses into the cornea.

**Treatment and Management**
*   **Conservative:** The vast majority of cases require no medical treatment. Patient reassurance is key.
*   **Medical:** Frequent use of artificial tears, lubricating drops, or ointments to manage dry eye symptoms and stabilize the tear film. If pingueculitis occurs, a short course of topical corticosteroids or non-steroidal anti-inflammatory drugs (NSAIDs) may be prescribed.
*   **Surgical:** Excision is rarely indicated but can be performed for cosmetic reasons, if the nodule severely interferes with contact lens wear, or if it causes chronic, refractory irritation.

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

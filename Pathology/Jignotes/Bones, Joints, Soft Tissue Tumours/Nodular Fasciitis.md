---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 985
---

# Nodular Fasciitis

The provided sources mention "nodular fasciitis" exclusively in the index as a topic under soft tissue tumors, but they do not contain substantive text covering its pathogenesis, clinical features, or morphology. Therefore, the following comprehensive overview is based entirely on information from outside of the given sources, and you may want to independently verify this information.

**Overview of Nodular Fasciitis**
Nodular fasciitis is a benign, rapidly growing, self-limiting proliferation of fibroblasts and myofibroblasts. Because of its rapid growth, high cellularity, and mitotic activity, it is often clinically and histologically mistaken for a malignant sarcoma, earning it the designation of a "pseudosarcomatous" lesion.

**Clinical Features**
* **Age and Demographics:** It typically affects young adults between the ages of 20 and 40, though it can occur at any age.
* **Location:** The most common location is the upper extremity (particularly the volar aspect of the forearm), followed by the trunk and the head/neck region.
* **Presentation:** Patients usually present with a solitary, rapidly growing subcutaneous mass that develops over a few weeks. The nodule is typically small (less than 3 cm in diameter), well-circumscribed, and may be slightly painful or tender.
* **History of Trauma:** Although historically considered a reactive lesion, a definitive history of prior localized trauma is reported in only about 10% to 15% of cases.

**Pathogenesis**
While traditionally viewed as a purely reactive inflammatory process, recent molecular studies have identified a recurrent somatic gene fusion—*MYH9-USP6*—in the majority of nodular fasciitis cases. This finding suggests that it is actually a transient, self-limiting clonal neoplasm rather than a simple reactive condition.

**Morphology**
* **Gross Appearance:** The lesion appears as a small, unencapsulated, nodular mass. The cut surface is typically gray-white, firm, and may have a gelatinous or mucoid appearance depending on the stromal content.
* **Microscopic Features:**
  * **Cellularity and Architecture:** The lesion is composed of plump, randomly oriented or loosely arranged spindle-shaped fibroblasts and myofibroblasts. They form short, irregular, intersecting fascicles.
  * **"Tissue Culture" Appearance:** The cells have a characteristic "tissue culture-like" appearance, resembling plump cells growing loosely *in vitro*.
  * **Stroma:** The background stroma varies from myxoid (mucoid/feathery) in early active lesions to more densely collagenous in older, resolving lesions.
  * **Mitotic Activity:** Mitotic figures are typically abundant, reflecting the rapid growth, but *atypical* mitotic figures are strictly absent. 
  * **Additional Findings:** Extravasated red blood cells within the stroma are a classic diagnostic clue. A mild sprinkling of chronic inflammatory cells (lymphocytes and macrophages) is also usually present.

**Diagnosis and Clinical Course**
The primary importance of diagnosing nodular fasciitis is to avoid confusing it with an aggressive soft tissue sarcoma (such as fibrosarcoma). Excisional biopsy is both diagnostic and curative. The lesion is entirely benign, and spontaneous regression has been documented even after incomplete biopsy. Recurrence after surgical excision is exceedingly rare; if a lesion recurs, the initial diagnosis should be heavily questioned and reconsidered.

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

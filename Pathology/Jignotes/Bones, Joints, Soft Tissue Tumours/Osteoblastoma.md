---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 958
---

# Osteoblastoma

**Osteoblastoma** (sometimes referred to as **giant osteoid osteoma**) is an uncommon **benign bone-forming tumour** characterized by the direct synthesis of **[[osteoid]]** and **woven bone** by neoplastic cells. It shares identical histological features with **[[osteoid osteoma]]** but is distinguished primarily by its larger size, distinct anatomic locations, and different clinical behavior. 

#### Clinical Features
*   **Size:** By definition, the tumor is larger than 2 cm in diameter. Some older literature notes it as being greater than 1 cm, but the 2 cm threshold is classically used to differentiate it from **osteoid osteoma**.
*   **Age and Gender:** It typically affects slightly older patients compared to osteoid osteoma, predominantly manifesting in young adults.
*   **Skeletal Distribution:** It preferentially involves the **medulla** of the **posterior elements** of the **vertebrae** (spine). Other common sites include the **ribs**, **ilium**, and the shafts of **long bones** such as the **femur**. 
*   **Symptoms:** The classical presentation is a dull, aching **bone pain**. Unlike osteoid osteoma, the pain is *not* typically characterized as localized night pain, and importantly, it is *not* relieved by **[[Aspirin#Aspirin|Aspirin]]** or **NSAIDs**. In some cases, it may present as a painless swelling.

#### Radiological Features
*   Presents as a radiolucent mass that is > 2 cm in size. 
*   Unlike osteoid osteoma, **osteoblastoma** does *not* present with an intense surrounding zone of dense **reactive bone formation** (sclerosis). 

> [!warning] Diagram Alert
> Radiographic comparison showing a small lucent nidus with thick sclerotic rim (osteoid osteoma) versus a larger, expansile lucent lesion without intense sclerosis in the posterior elements of a vertebra (osteoblastoma)

#### Pathology and Morphology

**Gross Morphology**
*   Forms a well-demarcated, hemorrhagic, and gritty mass located within the **medullary cavity**.
*   It lacks the thick, bony reactive rim that characteristically encases an osteoid osteoma.

**Microscopic Features**
Histologically, the distinction between **osteoid osteoma** and **osteoblastoma** is generally not obvious. The hallmark microscopic features include:
*   **Nidus** formation composed of randomly interconnecting **trabeculae** of **woven bone** and **osteoid matrix**.
*   The bony trabeculae are prominently rimmed by a single layer of plump, active **[[osteoblasts]]**.
*   The intervening stroma is composed of highly vascularized, loose **connective tissue**.
*   Multinucleated **giant cells** resembling **[[osteoclasts]]** are frequently scattered throughout the vascular stroma.
*   Over time, some of the trabeculae may undergo mineralization and become calcified.

#### Comparison Table: Osteoblastoma vs. Osteoid Osteoma

| Feature | Osteoblastoma | Osteoid Osteoma |
| :--- | :--- | :--- |
| **Size** | > 2 cm (Giant osteoid osteoma) | < 2 cm |
| **Common Sites** | **Vertebrae** (posterior elements), ribs, long bones | **Cortex** of long bones (e.g., femur, tibia) |
| **Location within Bone** | Usually **medulla** | Usually **cortex** |
| **Pain Characteristics** | Dull ache, not severe at night | Severe localized night pain |
| **Response to NSAIDs/Aspirin**| Not relieved | Promptly relieved |
| **Radiology (Reactive Bone)** | Minimal or absent surrounding sclerosis | Intense surrounding sclerotic bony reaction |
| **Histology** | Identical (trabeculae rimmed by osteoblasts) | Identical (trabeculae rimmed by osteoblasts) |

#### Fun Mnemonic to Remember Osteoblastoma!

Remember the acronym **BLAST** to recall the distinct features of an Osteo**BLAST**oma:
*   **B**igger size (> 2 cm)
*   **L**ocated in the spine (posterior elements of vertebrae)
*   **A**spirin and **NSAIDs** do *not* relieve the pain!
*   **S**clerosis (reactive bone formation) is absent or minimal
*   **T**issue histology is exactly the same as osteoid osteoma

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

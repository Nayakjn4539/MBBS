---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 965
---

# Aneurysmal Bone Cyst

### Aneurysmal Bone Cyst (ABC)

An Aneurysmal Bone Cyst (ABC) is a benign, tumour-like lesion of the bone that is characterised by expansile, blood-filled spaces separated by connective tissue septae. It must be carefully distinguished from true neoplasms clinically, radiologically, and morphologically.

#### Topography and Common Sites
*   **Most Common Sites:** The metaphysis of long bones (particularly the humerus, femur, and tibia).
*   **Other Sites:** Posterior elements of the vertebral column (vertebral bodies).

#### Aetiopathogenesis
*   The exact pathogenesis remains unclear.
*   It is generally proposed that the condition arises from a persistent, localized alteration in haemodynamics (venous obstruction or arteriovenous fistulas) leading to increased venous pressure, haemorrhage, and secondary bone resorption.

#### Clinical Features
*   **Growth:** The lesion typically enlarges slowly over a period of years.
*   **Symptoms:** Patients commonly present with localized pain and tenderness over the affected bone.
*   **Complications:** The expansile nature weakens the cortical bone, frequently leading to a pathological fracture. 

#### Radiological Appearance
*   On X-ray, it presents as a highly characteristic **ballooned-out, expansile lesion** located underneath the periosteum. 

> [!warning] Diagram Alert
> Radiograph of a long bone showing a prominent, ballooned-out expansile radiolucent mass in the metaphyseal region with a thin rim of subperiosteal bone

#### Morphological Features

**Gross Pathology:**
*   Macroscopically, it forms a large haemorrhagic mass.
*   The outer surface is covered by a delicate, thinned-out shell of reactive bone.
*   On cut section, it reveals a spongy, cystic appearance filled with dark blood.

**Microscopic Pathology:**
*   The lesion is composed of multiple blood-filled aneurysmal spaces of highly variable sizes.
*   Some of these cystic spaces may be lined by flattened [[Mechanisms maintining Fluidity of Blood|endothelium]].
*   The cystic spaces are divided by highly cellular connective tissue septae.
*   Within these septae, there is an abundance of osteoclast-like multinucleate giant cells, osteoid tissue, and reactive trabeculae of bone. 
*   Areas of fresh and old haemorrhage (with haemosiderin pigment) are invariably present.

> [!warning] Diagram Alert
> Microscopic view of an aneurysmal bone cyst showing large blood-filled cystic spaces separated by connective tissue septae containing numerous osteoclast-like multinucleated giant cells and areas of osteoid

#### Differential Diagnosis
Histologically, an Aneurysmal Bone Cyst can mimic other giant cell-rich or haemorrhagic bone lesions. It is imperative to differentiate it from true malignancies.

| Feature | Aneurysmal Bone Cyst | [[Giant cell tumour]] (Osteoclastoma) | Telangiectatic osteosarcoma |
| :--- | :--- | :--- | :--- |
| **Nature of Lesion** | Benign, tumour-like | Locally aggressive neoplasm | Highly malignant sarcoma |
| **Key Histology** | Blood-filled spaces divided by septae containing giant cells and normal fibroblasts | Sheets of mononuclear stromal cells uniformly interspersed with multinucleate giant cells | Large, highly atypical, pleomorphic malignant cells producing osteoid |
| **Atypia/Mitoses** | Absent | Mild to moderate | Marked cellular pleomorphism and frequent atypical mitoses |

#### Quick Memory Aid (Mnemonic)
To remember the core concepts of an ABC, think of the letters **A-B-C**:
*   **A**ltered haemodynamics (the proposed pathogenesis).
*   **B**allooned-out expansile lesion on X-ray.
*   **C**onnective tissue septae containing multinucleated giant cells separating **C**avities of blood.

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

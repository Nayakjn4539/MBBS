---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 271
---

# Dermoid Cyst

[[Dermoid cysts]], also referred to as congenital inclusion dermoid cysts, are benign developmental anomalies that result from trapped ectodermal tissue along embryonic closure zones. Because they can communicate with deeper structures, they require careful evaluation prior to any surgical intervention.

#### Clinical Features
*   **Age of Onset:** They usually present within the first year of life, and approximately 70% of lesions are identified by the age of 5 years. If a cystic lesion appears before puberty, a dermoid cyst should be strongly suspected over a simple epidermoid cyst.
*   **Palpation and Appearance:** They present as firm, nonpulsatile subcutaneous nodules that are cystic to the touch and do not transilluminate. 
*   **Surface Features:** While they are usually not attached to the overlying skin, a visible punctum or pit may be present. The presence of a projecting tuft of hair (a "fawn's tail") from the pit highly suggests an underlying sinus tract or cyst.
*   **Deep Attachment:** There is often tethering to underlying tissues, and an underlying bony defect may be palpable or visible on imaging.

#### Anatomical Distribution
Dermoid cysts classically arise along the lines of embryonic fusion.
*   **Head and Neck:** Above the lateral end of the eyebrow (known as an external angular dermoid), the nasal root, the midline of the forehead, over the mastoid process, the floor of the mouth, and anywhere along the midline of the scalp from the frontal to the occipital region.
*   **Trunk and Body:** The chest, back, abdomen, and the perianal area.
*   *Genetics:* Nasal and external angular dermoids may occasionally occur in multiple family members, suggesting a potential genetic component.

> [!warning] Diagram Alert
> Illustration of an infant's head and neck demonstrating the typical embryonic closure lines and common locations of dermoid cysts, highlighting the external angular eyebrow, nasal root, and midline neck.

#### Histopathology
*   The cyst wall is lined by a keratinizing stratified squamous epithelium.
*   The defining histologic feature is the presence of mature skin appendages within the cyst wall, including lanugo hair, [[sebaceous glands]], and [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]]. 
*   The cyst cavity contains keratin, sebum, and hair.
*   Some cysts may display a red, undulating cuticle that sharply resembles shark's teeth.

#### Complications & Associated Syndromes
*   **Rupture and Infection:** Rupture of the cyst leads to the extrusion of hair and keratin into the dermis, inciting a severe foreign body reaction and local inflammation.
*   **Deep Tracts:** Because midline dermoids can have sinus tracts connecting to the pleura or the [[central nervous system]], superficial infections can easily track inward, causing life-threatening CNS or pulmonary infections.
*   **Spinal Dysraphism:** Midline cysts over the lower spine are closely linked to occult spinal dysraphism. They are associated with the tethered cord syndrome, which can lead to delayed ambulatory difficulties.
*   Patients who have undergone surgical repair for [[Neural Tube defects|spina bifida]] frequently develop dermoid cysts over the repaired portion of their spinal column.

#### Diagnosis & Management
*   **Imaging:** Any midline cutaneous mass, cyst, or pit (especially on the scalp, nasal root, or back) requires intensive radiologic evaluation prior to biopsy. [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] is the most sensitive modality to rule out a connecting sinus to the dura mater. 
*   **Surgical Warning:** *Never* attempt to biopsy or routinely excise a midline sacrococcygeal lipoma or dermoid cyst without prior neurosurgical consultation, as it may be a lipomeningocele with communicating sinuses.
*   **Treatment:** Once intracranial or intraspinal extension is ruled out, complete surgical excision of the cyst and any associated sinus tracts is the treatment of choice.

#### Clinical Comparison: Epidermoid vs. Dermoid Cysts

| Feature | Epidermoid Cyst | Dermoid Cyst |
| :--- | :--- | :--- |
| **Age of Onset** | Post-pubertal | Present at birth or early childhood (typically < 5 years) |
| **Pathogenesis** | Follicular occlusion or epidermal implantation | Trapped ectoderm at embryonic fusion planes |
| **Typical Locations** | Face, upper back, retro-auricular area | Lateral eyebrow, nasal root, midline scalp, midline spine |
| **Histology** | Stratified squamous epithelium | Stratified squamous epithelium *with* adnexal structures (hair, glands) |
| **Risk of CNS Connection**| None | High (for midline lesions) |

#### Quick Mnemonic
Remember **DERMOID** to recall key facts:
*   **D**evelopmental anomaly (embryonic fusion lines)
*   **E**xternal angular (lateral eyebrow) is a classic site
*   **R**upture causes severe foreign body reaction
*   **M**idline lesions require caution
*   **O**ccult spinal dysraphism (check the lower back)
*   **I**maging (MRI) is mandatory before biopsy of midline cysts
*   **D**ermal appendages (hair, sebaceous glands) present histologically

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

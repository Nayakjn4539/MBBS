---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1080
---


*Important Note: The following comprehensive medical notes contain information drawn from external medical literature beyond the provided references, which you may want to independently verify.*

# **Conjunctival Scarring (Cicatrizing Conjunctivitis)**

Conjunctival scarring (also known as cicatrizing conjunctivitis) is a severe, potentially blinding pathologic process characterized by the chronic inflammation and subsequent replacement of normal conjunctival mucosa with dense fibrous connective tissue. 

### **Aetiology**

The causes of conjunctival scarring can be divided into infectious, autoimmune, traumatic, and iatrogenic categories.

| Broad Category | Specific Disease / Agent | Key Pathologic Features |
| :--- | :--- | :--- |
| **Infectious** | [[Trachoma]] | Caused by [[Chlamydia trachomatis]] (serovars A, B, Ba, C). The leading infectious cause of global blindness. |
| | Adenoviral keratoconjunctivitis | Severe membranous forms can leave residual subepithelial scarring. |
| **Autoimmune** | Ocular cicatricial pemphigoid (OCP) | A [[Type II hypersensitivity reaction]] with autoantibodies targeting the basement membrane zone. |
| | [[Stevens-Johnson syndrome]] (SJS) | An acute, severe mucocutaneous reaction often triggered by medications or infections. |
| | [[Hematopoetic Stem cell Transplantation\|Graft-versus-host disease]] (GVHD) | Commonly follows allogeneic stem cell transplantation; involves T-cell mediated attack on conjunctival tissues. |
| **Trauma / Toxins**| [[Chemical burns]] | Particularly alkali burns (which penetrate deeper due to [[saponification]] of fats) and acid burns (which cause coagulative necrosis). |
| **Iatrogenic** | Chronic topical medications | Long-term use of anti-glaucoma drops (e.g., pilocarpine, timolol) containing toxic preservatives. |

### **Funny & Easy Mnemonic for Causes**
Remember the major causes of conjunctival scarring with the mnemonic **TRACTS**:
*   **T** – Trachoma
*   **R** – Radiation / [[Rosacea]] (Ocular)
*   **A** – Alkali burns (and Acid)
*   **C** – Cicatricial pemphigoid
*   **T** – Toxic eye drops
*   **S** – Stevens-Johnson syndrome

---

### **Pathogenesis**

The development of a conjunctival scar follows a progressive cycle of injury, inflammation, and abnormal tissue repair:

1. **Initial Insult:** The primary agent (microbe, autoantibody, or chemical) damages the conjunctival epithelium and underlying substantia propria.
2. **Chronic Inflammation:** Continuous recruitment of [[macrophages]], [[T lymphocytes]], and [[Neutrophil Structure and Function|eosinophils]] into the conjunctiva.
3. **Fibroblast Activation:** Inflammatory cells release pro-fibrotic cytokines (especially Transforming growth factor-beta or TGF-beta), which stimulate local [[Scleroderma|fibroblasts]].
4. **Extracellular Matrix Deposition:** Fibroblasts synthesize excessive amounts of Type I collagen and Type III collagen in the subepithelial layers.
5. **Tissue Contraction:** The newly formed granulation tissue matures into a fibrous scar that contracts over time, physically distorting the ocular anatomy.

> [!warning] Diagram Alert
> flowchart demonstrating the pathogenesis of conjunctival scarring from initial injury to eventual corneal blindness

---

### **Morphologic Features (Gross and Microscopic)**

#### **Gross / Clinical Pathology**
*   **Fornix foreshortening:** Shallowing of the deep conjunctival pockets (fornices), severely limiting eye movement.
*   **Symblepharon:** Fibrous adhesions connecting the palpebral conjunctiva (lining the eyelid) directly to the bulbar conjunctiva (covering the globe).
*   **Entropion:** Inward turning of the eyelid margin due to the contraction of the fibrous scar.
*   **Trichiasis:** Misdirection of eyelashes so they continually abrade the [[cornea]].
*   **Ankyloblepharon:** Complete fusion of the upper and lower eyelids.

#### **Histopathology**
*   **Epithelial Changes:** Squamous metaplasia is a hallmark, where the normal non-keratinized stratified columnar epithelium transforms into keratinized stratified squamous epithelium.
*   **Loss of specialized cells:** Marked depletion or complete absence of mucin-secreting goblet cells.
*   **Stromal Changes:** The loose vascular tissue of the substantia propria is replaced by dense, haphazardly arranged collagen bundles.
*   **Inflammatory Infiltrates:** Persistent presence of chronic inflammatory cells, including [[lymphocytes]] and plasma cells. In ocular cicatricial pemphigoid, [[immunofluorescence]] will show a continuous linear band of [[IgG]] and/or Complement C3 at the epithelial basement membrane.

---

### **Clinical Consequences and Complications**

The end-stage result of progressive conjunctival scarring is profound disruption of the ocular surface ecosystem:
1. **Severe Dry Eye Syndrome:** Destruction of goblet cells (loss of mucin) and occlusion of the ducts of the [[lacrimal gland]] and accessory lacrimal glands (loss of aqueous tears) lead to severe desiccation.
2. **Corneal Ulceration:** Constant mechanical trauma from trichiasis combined with a lack of protective tears leads to breakdown of the corneal epithelium.
3. **Corneal Opacification:** The normally transparent cornea becomes vascularized (corneal neovascularization) and scarred, ultimately culminating in irreversible [[blindness]].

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

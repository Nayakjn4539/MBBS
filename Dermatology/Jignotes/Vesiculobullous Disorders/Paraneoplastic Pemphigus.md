---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 39
---

# Paraneoplastic Pemphigus

### Paraneoplastic Pemphigus (PNP)

**Definition and Etiology**
Paraneoplastic pemphigus is a severe, autoimmune mucocutaneous disease that develops secondary to an underlying [[Clinical Aspects of Neoplasia|neoplasia]]. It is characterized by extensive blistering and is frequently associated with both hematological and non-hematological disorders.

**Associated Neoplasms**
The condition is obligately linked to internal malignancies. A thorough systemic evaluation to rule out an underlying tumor is critical.

*Mnemonic to remember associated tumors:* **CLoT** (Because [[Molecualr Basis of Cancer|cancer]] "clots" the immune system)
*   **C** - Castleman tumor
*   **Lo** - [[Lymphoma]] (especially [[Non-Hodgkin lymphoma|Non-Hodgkin's lymphoma]] and [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]])
*   **T** - [[Thymoma]]

**Clinical Features**
The clinical presentation of paraneoplastic pemphigus is highly polymorphic, typically involving florid lesions on the mucous membranes followed by widespread lesions on the skin.

*Mucosal Involvement:*
*   Painful, indolent, and recalcitrant mucosal lesions are a constant feature of the disease.
*   Severe erosions can extensively involve the [[oropharynx]], [[nasopharynx]], [[tongue]], and the vermilion of the lips.
*   Other commonly affected mucosal surfaces include the conjunctiva, anogenital region, and esophagus.

*Cutaneous Involvement:*
*   Skin lesions generally appear after a variable period following the onset of mucosal lesions and tend to erupt in waves. 
*   They most commonly affect the upper trunk, head, neck, and proximal extremities.
*   Because the presentation is highly variable, several morphological patterns can be seen.

**Table 1: Morphological Variants of Cutaneous Lesions in Paraneoplastic Pemphigus**

| **Morphological Variant** | **Description & Location** |
| --- | --- |
| **[[Erythema multiforme]]-like** | Presence of atypical target lesions and polycyclic lesions, frequently found on the acral parts. |
| **[[Lichen planus]]-like** | Lichenoid lesions that often present on the acral parts. |
| **[[Pemphigus vegetans]]-like** | Evolve from a flaccid blister into a plaque, notably affecting the [[larynx]] and [[pharynx]]. |
| **[[Bullous pemphigoid]]-like** | Tense blisters resembling classical pemphigoid presentations. |

> [!warning] Diagram Alert
> Patient displaying polymorphic skin manifestations including erythema multiforme-like and lichenoid lesions on acral parts, alongside severe, recalcitrant erosions of the oral mucosa

**Histopathology**
*   A characteristic histological feature that differentiates paraneoplastic pemphigus from other forms of [[pemphigus]] is the presence of a vacuolar interface dermatitis.

**Associated Conditions & Complications**
*   Patients may suffer from concurrent autoimmune phenomena or systemic conditions such as [[myasthenia gravis]].
*   A severe, potentially fatal pulmonary complication strongly associated with this disease is bronchiolitis obliterans.

**Management and Treatment**
*   **Tumor Extirpation:** The most critical step in management is the detection and removal or treatment of the underlying neoplasm, which frequently leads to clinical improvement of the skin lesions.
*   **Targeted Therapies:** Promising results have been documented using targeted therapies when treating patients whose paraneoplastic pemphigus is driven by underlying B-cell lymphomas.
*   **Symptomatic & Wound Care:** For patients with extensive erosive areas, the application of Biobrane (a biosynthetic dressing) can be utilized over the denuded skin to provide relief from the severe pain experienced by these individuals.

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

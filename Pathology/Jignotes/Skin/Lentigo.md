---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 907
---

# Lentigo

*Note: The detailed pathological mechanisms, histological features, and clinical syndromes associated with lentigines provided below are drawn from general medical knowledge to provide a comprehensive response, as the provided sources only reference this condition briefly in the index. You may want to independently verify this information.*

### Definition and Core Concepts
A lentigo (plural: lentigines) is a small, sharply circumscribed, pigmented macule surrounded by normal-appearing skin. Pathologically, it is defined by a localized melanocytic hyperplasia (an absolute increase in the number of melanocytes) restricted to the basal cell layer of the [[epidermis]]. 

### Classification of Lentigines
Lentigines are broadly classified based on their etiology and clinical presentation:

*   **Lentigo Simplex**: The most common form, typically appearing in childhood. It is *not* induced by sun exposure and can occur on any cutaneous surface or mucous membrane.
*   **Solar Lentigo (Actinic Lentigo / Liver Spots)**: Highly prevalent in older adults and directly associated with chronic ultraviolet (UV) radiation damage. Typically found on sun-exposed areas like the face, dorsum of hands, and extensor forearms.
*   **Lentigo Maligna**: A premalignant condition representing a type of melanoma in situ. It occurs on severely sun-damaged skin, particularly on the face of the elderly, and can progress to lentigo maligna melanoma.

### Pathogenesis
The exact molecular trigger for simple lentigines remains idiopathic. However, for a solar lentigo, chronic UV radiation induces local proliferation of melanocytes and increased melanin synthesis. Unlike an ephelis (freckle), where only the *production* of melanin is increased, a lentigo involves an actual proliferation (hyperplasia) of the melanocytes themselves.

### Gross and Microscopic Morphology
Grossly, lentigines present as well-demarcated, uniformly brown-to-black macules that typically measure 5-10 mm in diameter. They do not darken after sun exposure (unlike freckles).

**Microscopic Features (Histopathology):**
*   **Melanocytic Hyperplasia**: Increased number of single melanocytes distributed along the dermoepidermal junction.
*   **Elongation of Rete Ridges**: The epidermal rete ridges become elongated, club-shaped, and hyperpigmented, often described as resembling "dirty feet" or "hockey sticks" extending into the papillary dermis.
*   **Absence of Melanocytic Nests**: The melanocytes remain as single cells. If nests (clusters) of melanocytes are observed, the lesion is classified as a junctional nevus.
*   **Melanin Incontinence**: Increased melanin pigment is seen in the basal keratinocytes, and pigment-laden [[macrophages]] (melanophages) may be present in the upper dermis.

> [!warning] Diagram Alert
> Histological comparison flowchart showing Normal Skin vs. Ephelis (increased melanin only) vs. Lentigo (increased melanocytes + elongated rete ridges) vs. Junctional Nevus (melanocytic nests)

### Differential Diagnosis of Flat Pigmented Lesions

| Feature | Ephelis (Freckle) | Lentigo | Junctional Nevus |
| :--- | :--- | :--- | :--- |
| **Melanocyte Number** | Normal | Increased | Increased |
| **Growth Pattern** | Normal basal layer | Single cells scattered along basal layer | Nests (clusters) of cells at the junction |
| **Rete Ridges** | Normal | Elongated ("dirty feet") | Normal to slightly elongated |
| **Response to Sunlight** | Darkens with sun exposure | No change with sun exposure | No change with sun exposure |

### Associated Clinical Syndromes
The presence of multiple lentigines should raise clinical suspicion for several inherited genetic syndromes:

1.  **[[Peutz-Jeghers Syndrome]]**:
    *   *Pathology*: An autosomal dominant condition characterized by perioral and lip lentigines associated with [[Hamartomatous Polyps - Juvenile#Hamartomatous Polyps|hamartomatous polyps]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
    *   *Mnemonic*: **P-J** = **P**igmented macules + **J**ejunal polyps.
2.  **LEOPARD Syndrome** (Multiple Lentigines Syndrome):
    *   *Pathology*: An autosomal dominant condition caused by mutations in the *PTPN11* gene.
    *   *Mnemonic*: **LEOPARD** 
        *   **L**entigines (multiple)
        *   **E**lectrocardiographic (ECG) conduction abnormalities
        *   **O**cular hypertelorism
        *   **P**ulmonary stenosis
        *   **A**bnormal genitalia
        *   **R**etardation of growth
        *   **D**eafness (sensorineural)
3.  **Carney Complex**:
    *   *Pathology*: Characterized by cutaneous lentigines, myxomas (especially cardiac myxomas), and endocrine overactivity (e.g., Cushing syndrome).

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

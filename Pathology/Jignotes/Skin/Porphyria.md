---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 934
---

# Porphyrias (Focus on Skin / Cutaneous Manifestations)

### Definition and Pathogenesis

[[Porphyrias]] are a heterogeneous group of rare metabolic disorders resulting from a disturbance or specific enzyme deficiency in the heme biosynthetic pathway.

- Due to the enzyme defect, precursors of heme known as porphyrin intermediates or [[porphyrins]] (which are red and purple pigments) accumulate in the blood.
- These `porphyrins` subsequently get deposited in the `skin` and other organs, and are excreted in the `urine and `feces.

> [!warning] Diagram Alert
> Flowchart illustrating the steps of the heme biosynthetic pathway highlighting specific enzyme deficiencies and the corresponding accumulated porphyrin intermediates

### Classification of Porphyrias

Based on the primary site of expression and clinical presentation, `porphyrins` are classified into multiple schemes.

#### 1. Based on Site of Expression

- **Erythropoietic porphyrias:** Primarily affect the `skin` (associated with bone marrow heme synthesis).
- **Hepatic porphyrias:** Primarily affect the [[Examination of the Newborn#Nervous System|nervous system]] (associated with liver cytochrome synthesis).

#### 2. Based on Clinical Presentation

- **Acute porphyrias:** Present with acute neurovisceral attacks.
- **Non-acute (Cutaneous) porphyrias:** Present predominantly with `photosensitivity and isolated skin lesions.

### Cutaneous Porphyrias

Cutaneous manifestations are the hallmark of non-acute porphyrias and some mixed acute porphyrias. The accumulated `porphyrins` in the skin absorb light, generating a phototoxic reaction that leads to cutaneous damage.

**Major Cutaneous Porphyrias (Photosensitivity-predominant):**

1. [[Porphyria cutanea tarda]] (PCT)
2. [[Congenital erythropoietic porphyria]] (CEP)
3. `Erythropoietic protoporphyria (EPP)

**Acute Porphyrias with Cutaneous Features:**

- `Variegate porphyria (VP): Presents with acute neurovisceral attacks plus skin fragility and bullae.
- Hereditary coproporphyria (HCP): Presents with acute neurovisceral attacks plus skin fragility and `bullae`.

> _Mnemonic to remember Porphyrias with Cutaneous features:_
> **C**utaneous **P**orphyrias **H**ave **V**isible **E**ruptions
> **C**ongenital erythropoietic porphyria
> **P**orphyria cutanea tarda
> **H**ereditary coproporphyria
> **V**ariegate porphyria
> **E**rythropoietic protoporphyria

### Clinical Features (Cutaneous Manifestations)

Patients with cutaneous porphyrias present with prominent skin findings upon exposure to sunlight or minimal trauma.

- **Photosensitivity:** The classic and hallmark clinical presentation triggered by sun exposure.
- **Skin Fragility:** Minor physical trauma can lead to easy tearing and shearing of the `skin`.
- **Vesiculobullous Lesions:** Formation of `bullae` (fluid-filled blisters) predominantly on sun-exposed areas such as the face, dorsal hands, and arms.

### Laboratory Diagnosis of Cutaneous Porphyrias

Diagnosis relies on identifying the specific `heme precursors accumulating in the `urine`, `feces`, and [[Red Cells|erythrocytes]].

**Diagnostic Patterns in Cutaneous Porphyrias**

| Porphyria Type                          | Urine                                      | Feces                  | Erythrocytes    |
| :-------------------------------------- | :----------------------------------------- | :--------------------- | :-------------- |
| **Congenital erythropoietic porphyria** | `Uroporphyrinogen I, `Coproporphyrinogen I | `Coproporphyrinogen I` | -               |
| **Porphyria cutanea tarda**             | `Uroporphyrin                              | `Isocoproporphyrinogen | -               |
| **Erythropoietic protoporphyria**       | -                                          | -                      | `Protoporphyrin |

**Diagnostic Patterns in Acute Porphyrias with Skin Manifestations**

| Porphyria Type                | Deficient Enzyme            | Initial Test / Key Findings                |
| :---------------------------- | :-------------------------- | :----------------------------------------- |
| **Variegate porphyria**       | `Protoporphyrinogen oxidase | Elevated urinary [[porphobilinogen]] (PBG) |
| **Hereditary coproporphyria** | `Coproporphyrinogen oxidase | Elevated urinary `porphobilinogen` (PBG)   |

- **General Urine Findings:** During an attack or in certain porphyrias (like Acute Intermittent Porphyria), the `urine` may become brown, red, or black upon standing due to the spontaneous oxidation of accumulated `porphyrins`.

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

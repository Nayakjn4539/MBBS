---
status: pending
tags: []
  [
    Seminoma,
    Testicular_Tumour,
    Germ_Cell_Tumours,
    Dysgerminoma,
    Spermatocytic_Seminoma,
    Tumour_Markers,
    Cryptorchidism,
    Oncology,
  ]
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 761
---

# Seminoma Testis

### Classification and Epidemiology

`Seminoma is the most common malignant testicular tumour, comprising about 45% to 50% of all germ cell tumours of the testis. It belongs to the category of Seminomatous germ cell tumours (SGCTs).

- **Age of onset:** It has a peak incidence in the 3rd to 4th decade of life (20-40 years). It is practically never seen in infants.
- **Female counterpart:** The ovarian counterpart of a seminoma is the [[dysgerminoma]].
- **Risk factors:** There is a high association with [[cryptorchidism]] (undescended testis). Other factors include a genetic predisposition, specifically the presence of an `isochromosome 12p.

### Gross Morphology

- **Size and Shape:** The involved testis is enlarged (up to 10 times its normal size) but characteristically maintains its normal testicular contour.
- **Capsule:** The `tunica albuginea is generally intact and is rarely invaded by the tumor.
- **Cut Surface:** It displays a homogeneous, grey-white, fleshy, and lobulated appearance.
- **Secondary changes:** Unlike nonseminomatous tumors, [[Tissue Necrosis|necrosis]] and [[haemorrhage]] are exceedingly rare in classical seminomas.

> [!warning] Diagram Alert
> gross appearance of classical seminoma showing an enlarged testis with a homogeneous grey-white lobulated mass and an intact tunica albuginea

### Microscopic Features

The histopathological features of a classical `seminoma` are highly distinct and pathognomonic:

- **Architecture:** The tumour cells are arranged in solid sheets, cords, or columns, which are divided into poorly demarcated lobules by delicate `fibrous septa.
- **Cellular Morphology:** The typical `seminoma cell is large, round-to-polyhedral, and uniform in size.
- **Cell Membrane and Cytoplasm:** Cells have distinct, well-defined [[Cell Membrane|cell membranes]] with abundant clear cytoplasm. The clear appearance is due to the presence of glycogen, which stains positive with `Periodic acid-Schiff (PAS) stain.
- **Nucleus:** Characterized by a large, central, hyperchromatic nucleus containing one or two prominent `nucleoli. `Mitotic figures are generally infrequent.
- **Stroma:** The delicate `fibrous septa` are characteristically infiltrated by reactive [[T lymphocytes]]. Occasionally, poorly formed `granulomas may be seen.

### Immunohistochemistry and Tumor Markers

[[Immunohistochemistry]] plays a crucial role in confirming the diagnosis and ruling out mixed germ cell components.

- **Positive Markers:** The tumor cells characteristically stain positive for PLAP (Placental Alkaline Phosphatase), `c-kit (CD117), [[OCT3/4]], and `Nanog.
- **Negative Markers:** [[Alpha Fetoprotein|Alpha-fetoprotein]] ([[Acute flaccid paralysis|AFP]]) is **always negative**. Any elevation of AFP points towards a mixed tumor with a yolk sac component.
- **Special Considerations:** Serum [[Human chorionic gonadotropin]] (`hCG) is mildly elevated in about 10-15% of classical seminoma cases. This elevation occurs when scattered syncytiotrophoblastic giant cells are present within the tumor mass.

### Spread and Staging

- **Clinical Presentation Stage:** The vast majority of patients present with Stage I disease (tumor confined to the `testis, `epididymis, or `spermatic cord).
- **Lymphatic Spread:** Spread is common, orderly, and typically occurs first. It initially involves the retroperitoneal para-aortic lymph nodes, followed by mediastinal lymph nodes and supraclavicular lymph nodes.
- **Hematogenous Spread:** Metastasis via the bloodstream (to the lungs, liver, brain, and bones) is typically a late manifestation.

### Prognosis and Treatment

- Classical seminomas are extremely **radiosensitive**.
- Because they tend to remain localized for a long time and respond exceptionally well to radiotherapy, they carry an excellent prognosis with a cure rate of around 90%.

### Variant: Spermatocytic Seminoma (Spermatocytic Tumor)

This variant comprises 4-6% of cases and differs significantly from the classical type.

- **Age:** Occurs in older individuals, typically >65 years.
- **Gross Appearance:** Larger than classical seminoma; cut surface is pale grey, soft, and friable, sometimes mucoid.
- **Microscopy:** Characterized by three distinct cell populations:
  1.  Medium-sized cells (round nucleus, eosinophilic cytoplasm)
  2.  Smaller cells (resembling secondary spermatocytes with scanty cytoplasm)
  3.  Giant cells (mononucleated or multinucleated).
- **Distinguishing negative features:** Lacks lymphocytic infiltrate, lacks granulomas, lacks syncytiotrophoblasts, and does not originate from `intratubular germ cell neoplasia.
- **Prognosis:** Slow-growing tumor that rarely metastasizes; holds an excellent prognosis.

### Seminomatous vs. Non-Seminomatous Germ Cell Tumors (NSGCTs)

| Feature                 | Seminomatous Germ Cell Tumours (SGCTs)                               | Non-Seminomatous Germ Cell Tumours (NSGCTs)                               |
| :---------------------- | :------------------------------------------------------------------- | :------------------------------------------------------------------------ |
| **Gross features**      | Shape of testis maintained; `necrosis` and `haemorrhage` are rare.   | Shape distorted; extensive `necrosis` and `haemorrhage` are common.       |
| **Infiltration**        | Less tendency to infiltrate `tunica albuginea`, epididymis, or cord. | Greater tendency to infiltrate surrounding structures.                    |
| **Metastasis**          | Mainly lymphatic; hematogenous spread is late.                       | Hematogenous spread is early and more frequent.                           |
| **Response to Therapy** | Extremely radiosensitive.                                            | Radioresistant (more responsive to chemotherapy).                         |
| **Tumor Markers**       | `hCG` elevated in 15% cases; `AFP` is strictly negative.             | Frequent elevation of `hCG`, `AFP`, [[Lactate dehydrogenase\|LDH]], etc.. |
| **Prognosis**           | Good (excellent cure rates).                                         | Poor compared to SGCTs.                                                   |

### Fun Mnemonic to remember Classical Seminoma features

**SEMINOMA**
**S** - **S**yncytiotrophoblasts present in 15% (elevates hCG)
**E** - **E**xcellent prognosis
**M** - **M**onomorphic cells with clear cytoplasm (Glycogen/PAS +)
**I** - **I**ntact `tunica albuginea` (testis shape maintained)
**N** - **N**ecrosis and haemorrhage are rare
**O** - **O**CT3/4, PLAP, c-kit positive
**M** - **M**etastasizes via lymphatics initially
**A** - **A**FP is ALWAYS negative

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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

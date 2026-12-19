---
status: pending
tags: []
subject: Dermatology
topic: Genetic Pigmentary Disorders
up: 220
---

# Piebaldism

## Overview and Genetics
* **Inheritance Pattern:** Inherited as an **autosomal dominant trait**.
* **Primary Defect:** The disorder arises due to an embryological defect in the **neural crest**. Specifically, it involves the impaired migration, proliferation, or survival of **melanoblasts** (the precursors to mature pigment-producing cells) from the **neural crest** to the developing epidermis and hair follicles.

## Clinical Features
The clinical presentation of **piebaldism** is highly characteristic and typically stable from birth:
1. **White forelock**: This is the most classic hallmark of the disease. It presents as a distinct white bunch of hair located in the anterior frontal region (forehead). This localized absence of melanin in the hair shaft is also related to the broader concept of **poliosis circumscripta**.
2. **Depigmented patches**: Patients present with irregularly shaped, completely white patches of skin (leukoderma) that lack functioning **melanocytes**.
3. **Islands of normal skin**: A highly specific diagnostic finding is the presence of hyperpigmented or normally pigmented macules situated entirely *within* the white, depigmented patches.

> [!warning] Diagram Alert
> illustration showing the anterior face and upper trunk of a patient highlighting the classic white forelock and depigmented patches of skin that contain distinct islands of normal skin pigmentation

## Differential Diagnosis
It is crucial to differentiate **piebaldism** from other genetic and acquired pigmentary conditions that feature localized leukoderma or poliosis:

| Feature | **Piebaldism** | **[[Waardenburg syndrome]]** | **[[Vitiligo]]** |
| :--- | :--- | :--- | :--- |
| **Onset** | Congenital (present at birth) | Congenital (present at birth) | Acquired (usually later in life) |
| **Inheritance** | **Autosomal dominant trait** | Autosomal dominant | Polygenic / Autoimmune |
| **Pathology** | **Neural crest defect** | Neural crest defect | Autoimmune destruction of **melanocytes** |
| **Hair Findings** | **White forelock** | **White forelock** | Localized whitening can occur (leukotrichia) |
| **Skin Lesions** | Depigmented patches containing **islands of normal skin** | Depigmented patches | Depigmented macules that often expand |
| **Systemic Features** | Generally absent | Sensorineural hearing loss, dystopia canthorum, heterochromia iridis | Autoimmune thyroiditis, pernicious anemia |

## Easy to Remember Mnemonic
Remember the classic features of Piebaldism using the acronym **PIE**:
* **P** – **Patches of white skin** containing distinct "islands" of normal pigmentation.
* **I** – **Inheritance** is Autosomal Dominant.
* **E** – **Embryological defect** originating in the **neural crest** (resulting in the classic **white forelock**).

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

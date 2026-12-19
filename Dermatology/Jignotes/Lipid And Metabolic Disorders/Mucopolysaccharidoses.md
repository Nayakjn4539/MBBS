---
status: pending
tags: []
subject: Dermatology
topic: Lipid And Metabolic Disorders
up: 237
---
# Mucopolysaccharidoses

### Mucopolysaccharidoses Overview
Mucopolysaccharidoses (MPS) are a group of inherited [[lysosomal storage diseases]]. They are characterized by a defect in the enzymes responsible for the breakdown of specific [[glycosaminoglycans]], namely heparan sulfate and [[dermatan sulfate]]. This leads to the pathological accumulation of these substances in various tissues, resulting in multisystemic clinical manifestations.

---

### Hurler Syndrome (MPS-I)
Hurler syndrome represents the severe form of MPS-I, while Hurler-Scheie syndrome and Scheie syndrome represent the attenuated forms. 

**Etiology**
*   Caused by undetectable enzyme activity leading to the accumulation of heparan sulfate and dermatan sulfate.

**Systemic and Skeletal Features**
*   **Neurological:** Mental retardation.
*   **Abdominal/Genitourinary:** Hepatosplenomegaly, umbilical hernia, [[Inguinal Hernia]], and genital infantilism.
*   **Ophthalmological:** Corneal opacities.
*   **Skeletal Deformities:** [[Hydrocephalus]], kyphosis, and a gibbus deformity (cat-back shape). The joints are distorted, and hands are notably broad with claw-like fingers.

> [!warning] Diagram Alert
> Illustration of a patient with Hurler syndrome demonstrating the characteristic gibbus deformity, claw-like fingers, and facial dysmorphism

**Facial and Cutaneous Findings**
*   **Facies:** Facial dysmorphism consisting of a broad [[Congenital Syphilis|saddle nose]], thick lips, and a large tongue ([[macroglossia]]).
*   **Skin Texture:** Thickened skin with prominent ridges and grooves, primarily affecting the upper half of the body.
*   **Hair Alterations:** Profuse, fine lanugo hair over the entire body, coupled with large, coarse hair heavily distributed on the extremities.
*   **Pigmentary Changes:** Extensive [[dermal melanocytosis]] (blue pigmentation) with both a dorsal and ventral distribution. It features indistinct borders and runs a persistent or progressive clinical course.

---

### Hunter Syndrome (MPS-II)
Hunter syndrome is unique among this group of diseases due to its genetics and highly specific skin manifestations.

**Etiology**
*   **Inheritance:** X-linked recessive lysosomal storage disease.
*   **Enzyme Defect:** Deficiency of the enzyme iduronate-2-sulfatase.

**Cutaneous Findings**
*   **Diagnostic Skin Lesions:** The development of pebbly lesions in the skin is the *only* diagnostic skin change unique to the mucopolysaccharidoses. 
*   **Morphology:** Firm, flesh-colored to white papules and nodules that coalesce into a cobblestone or reticular pattern.
*   **Distribution:** Typically found on the upper back, neck, chest, proximal arms, or thighs.
*   **Onset:** Usually appears around 10 years of age.
*   **Pigmentary Changes:** Similar to Hurler syndrome, dermal melanocytosis can also occur.

> [!warning] Diagram Alert
> Close-up clinical photograph of the upper back showing the pathognomonic cobblestone/pebbly white papules seen in Hunter syndrome

**Histopathology of Skin Lesions**
*   Increased deposition of dermal mucin.
*   Presence of metachromatic granules in the cytoplasm of dermal fibroblasts, and occasionally within [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]] and epidermal keratinocytes.

---

### Comparison of Hurler and Hunter Syndromes

| Feature | Hurler Syndrome (MPS-I) | Hunter Syndrome (MPS-II) |
| :--- | :--- | :--- |
| **Enzyme Deficiency** | Enzyme breaking down heparan sulfate & dermatan sulfate (Undetectable) | Iduronate-2-sulfatase |
| **Inheritance** | Autosomal Recessive (implied/general rule for non-Hunter MPS) | X-linked Recessive |
| **Diagnostic Skin Lesion** | Generalized skin thickening, grooves/ridges | Pathognomonic pebbly/cobblestone papules and nodules |
| **Eye Involvement** | Corneal opacities prominent | Not typically highlighted by corneal opacities |
| **Hair Changes** | Profuse lanugo hair, coarse hair on extremities | Not specifically highlighted |
| **Shared Findings** | Dermal melanocytosis | Dermal melanocytosis |

---

### Memory Aids / Mnemonics

**HURLER** Syndrome:
*   **H** - **H**epatosplenomegaly & **H**ernias (umbilical/inguinal)
*   **U** - **U**ndetectable enzyme activity
*   **R** - **R**idges and grooves in thickened skin
*   **L** - **L**anugo hair all over the body
*   **E** - **E**yes have corneal opacities
*   **R** - **R**etardation (Mental)

**HUNTER** Syndrome:
*   *"The **Hunter** aims for the **X**"* $\rightarrow$ **X**-linked recessive inheritance.
*   *"The **Hunter** needs a clear ID"* $\rightarrow$ **Id**uronate-2-sulfatase deficiency.
*   *"The **Hunter** walks on a cobblestone/pebbly path"* $\rightarrow$ Pathognomonic cobblestone, pebbly papules/nodules on the upper back/chest.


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

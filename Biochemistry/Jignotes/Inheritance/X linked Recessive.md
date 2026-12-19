---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 759
---
# X linked Recessive

### Definition and Core Principles
In X-linked recessive inheritance, the mutant allele responsible for the disorder is located on the [[Abnormal sex chromosome Constitutions|X-chromosome]]. Because males possess only one X chromosome (XY) and females possess two (XX), the expression of these traits differs significantly between the sexes. 

*   **Males (XY):** Males are hemizygous for the X-chromosome. If a male inherits a single mutated X-chromosome, he will express the disease because there is no normal allele to mask the defect.
*   **Females (XX):** Females must inherit *two* mutated copies (one from each parent) to fully express the disease. If they inherit only one mutated allele, they become asymptomatic carrier females due to the presence of a normal allele on their second X-chromosome.

> [!warning] Diagram Alert
> Pedigree chart demonstrating X-linked recessive inheritance with a carrier mother and normal father, highlighting the Knight move pattern

### Characteristics of Transmission
The inheritance pattern of X-linked recessive traits follows specific predictable rules, often referred to as the **Knight move pattern of inheritance** (or criss-cross inheritance), where the trait alternates generations and jumps from mother to son.

1.  **Male-to-Male Transmission:** There is **NO male-to-male transmission**. An affected father passes his Y-chromosome to his sons, meaning his sons will never inherit the disease from him.
2.  **Affected Father to Daughters:** All female children of an affected father and a normal mother will inevitably inherit the defective X-chromosome, making 100% of them carrier females.
3.  **Carrier Mother to Children:** When a normal male mates with a carrier female, each pregnancy has the following probability distribution:
    *   25% chance of a **normal male**
    *   25% chance of an **affected male**
    *   25% chance of a **normal female**
    *   25% chance of a **carrier female**

### Summary of Offspring Probabilities

| Parental Genotypes | Sons | Daughters |
| :--- | :--- | :--- |
| **Normal Father (XY) + Carrier Mother (XcX)** | 50% Affected, 50% Normal | 50% Carriers, 50% Normal |
| **Affected Father (XcY) + Normal Mother (XX)** | 100% Normal | 100% Carriers |
| **Affected Father (XcY) + Carrier Mother (XcX)** | 50% Affected, 50% Normal | 50% Affected, 50% Carriers |

### Common X-Linked Recessive Disorders
A variety of metabolic and structural diseases follow this inheritance pattern. Notable examples include:

*   **[[Hemophilia A]] and [[Hemophilia B]]:** Bleeding disorders caused by deficiencies in [[Coagulation Cascade)|Factor VIII]] and Factor IX, respectively.
*   **[[Glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency):** Causes hemolytic anemia upon exposure to oxidative stress, such as [[antimalarial drugs]] or fava beans.
*   **[[Duchenne muscular dystrophy]] (DMD) and [[Becker muscular dystrophy]] (BMD):** Characterized by progressive muscle weakness due to a mutation in the dystrophin gene.
*   **Red-green color blindness:** A benign condition affecting the ability to distinguish certain colors.
*   **[[Lesch-Nyhan syndrome]]:** Caused by a complete deficiency of HGPRTase; manifests with [[Gout and Hyperuricemia|hyperuricemia]], [[Somatotropes|intellectual disability]], and characteristic compulsive self-mutilation.
*   **[[Copper|Menkes disease]] (Kinky hair syndrome):** Due to a mutation in the ATP7A gene, leading to defective copper transport and accumulation in tissues.
*   **[[Lysosomal storage disorders|Hunter syndrome]] (MPS II):** A type of [[Lysosomal storage disorders\|mucopolysaccharidosis]] caused by iduronate sulfatase deficiency; features coarse facial features and [[Chronic Liver Disease\|hepatosplenomegaly]] but *no* corneal clouding.
*   **[[Lysosomal Storage Diseases|Fabry's disease]]:** A sphingolipidosis caused by alpha-galactosidase deficiency; presents with angiokeratomas, [[Acute renal failure\|renal failure]], and burning pain in extremities.

### Fun Mnemonic for X-Linked Recessive Disorders

To remember the major X-linked recessive diseases, use this mnemonic:
**"The Hunter Men Fabricate Colors For Great Little Hemophiliacs"**

*   **Hunter** = Hunter syndrome
*   **Men** = Menkes disease / [[Muscular dystrophy]] (Duchenne/Becker)
*   **Fabricate** = Fabry's disease
*   **Colors** = [[Color blindness]]
*   **Great** = G6PD deficiency
*   **Little** = Lesch-Nyhan syndrome
*   **Hemophiliacs** = Hemophilia A & B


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

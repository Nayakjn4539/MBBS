---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1014
---

# Spinal Muscular Atrophy

### Spinal Muscular Atrophy (SMA)

#### Pathoanatomic Classification
*   **Spinal muscular atrophy** is a neuromuscular disorder resulting from a disease process affecting the **[[motor unit]]**.
*   Specifically, the primary site of the disease is the **anterior horn cell** of the spinal cord.
*   Unlike other motor neuron diseases such as **[[amyotrophic lateral sclerosis]]**, which presents with both upper and lower motor neuron signs, **spinal muscular atrophy** is characterized *exclusively* by lower motor neuron lesions **without upper motor neuron involvement**.

*Note: The following comprehensive details regarding the genetics, clinical subtypes, and histopathology of SMA are provided from external medical pathology expertise to ensure exam readiness, as this specific information is not from the provided sources. You may want to independently verify this information.*

#### Etiopathogenesis
*   **Inheritance:** Autosomal recessive.
*   **Genetic Mutation:** Homozygous deletion or mutation of the **SMN1 gene** (Survival Motor Neuron 1 gene) located on chromosome 5q.
*   **Mechanism:** The loss of the **SMN1 gene** leads to a marked deficiency of the **SMN protein**, which is critical for the survival and maintenance of **[[lower motor neurons]]** in the spinal cord. This results in progressive degeneration of the **anterior horn cells**, leading to denervation of the corresponding **skeletal muscle fibers**.

> [!warning] Diagram Alert
> Flowchart showing SMN1 gene mutation leading to decreased SMN protein, causing anterior horn cell degeneration, followed by skeletal muscle denervation and subsequent group muscle atrophy

#### Clinical Classification
Based on the age of onset and the maximum motor milestone achieved, SMA is traditionally divided into four main types:

| Type | Eponym | Age of Onset | Clinical Presentation | Lifespan / Prognosis |
| :--- | :--- | :--- | :--- | :--- |
| **Type I** | **Werdnig-Hoffmann disease** | At birth or < 6 months | Severe generalized weakness, "floppy infant" syndrome, areflexia, impaired swallowing and breathing. | Usually fatal by 2 years due to respiratory failure. |
| **Type II** | Intermediate SMA | 6 to 18 months | Child can sit independently but cannot stand or walk unaided. Proximal weakness. | Variable; survival into early adulthood is possible. |
| **Type III** | **Kugelberg-Welander disease** | > 18 months (Childhood) | Can stand and walk initially but experience progressive weakness later in life. Frequent falls. | Normal lifespan. |
| **Type IV** | Adult-onset SMA | > 21 years | Mild, slowly progressive proximal muscle weakness. | Normal lifespan. |

#### Morphologic Features
*   **Gross:** Muscle bulk is markedly reduced.
*   **Microscopic (Muscle Biopsy):**
    *   **Group atrophy** (Panfascicular Atrophy): Denervated muscle fibers become atrophic and are found in large, contiguous groups involving entire fascicles.
    *   Unlike adult denervation where fibers become angular, atrophic fibers in infantile SMA are characteristically very small and **rounded**.
    *   **Hypertrophied fibers**: Scattered, markedly enlarged **Type I muscle fibers** are often seen interspersed among the atrophic groups. This represents a compensatory hypertrophy of the few intact motor units.

#### Key Clinical Features & Signs
*   **Symmetric muscle weakness:** Predominantly proximal (legs more severely affected than arms).
*   **Hypotonia** and **Areflexia** (absent deep tendon reflexes due to disruption of the reflex arc at the anterior horn).
*   **Fasciculations**: Tongue fasciculations are a classic and highly tested hallmark, particularly in infants.
*   *Intact Sensory and Cognitive Function:* Sensation and intellect remain completely normal, helping differentiate SMA from central nervous system disorders.

#### Easy to Remember Mnemonic
To easily recall the core concepts of SMA for your exams, think of **SMA**:
*   **S** - **SMN1 gene** mutation / **Spinal cord** (**Anterior horn cells**)
*   **M** - **Motor neurons** strictly affected (Lower motor neurons only) / **Muscle atrophy**
*   **A** - **Areflexia** / **[[Autosomal recessive]]**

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

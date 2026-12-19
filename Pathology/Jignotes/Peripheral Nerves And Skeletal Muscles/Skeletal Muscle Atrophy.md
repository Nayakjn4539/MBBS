---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1003
---

# Skeletal Muscle Atrophy

## Etiology and Classification
Skeletal muscle atrophy is the reduction in size and mass of the skeletal muscle fibers, presenting either as an adaptive response or as a consequence of disease. The major types include:

1. **Neurogenic Atrophy (Denervation Atrophy)**
   *   Normal function of skeletal muscle is strictly dependent on its nerve supply.
   *   Damage to the nerves, specifically when a motor neuron or its axon degenerates, leads to progressive atrophy of the muscle fibers supplied by those nerves.
   *   This denervation process typically leads to the atrophy of both Type I muscle fibres (slow-twitch) and Type II muscle fibres (fast-twitch).

2. **Nutritional Atrophy**
   *   Arises during profound protein-calorie malnutrition, such as in [[Marasmus]].
   *   It is characterized by the utilization of skeletal muscle proteins as a source of energy after other reserves, such as adipose stores, have been completely depleted.

3. **Cachectic Atrophy (Cachexia)**
   *   Seen as marked muscle wasting in patients suffering from [[Molecualr Basis of Cancer|cancer]], [[AIDS]], and chronic inflammatory diseases.
   *   It is accompanied by progressive loss of body fat, profound weakness, anorexia, and [[Definition and Classification of Anemia|anaemia]].

4. **Primary Myopathic Atrophy**
   *   Associated with intrinsic muscle diseases like [[Muscular Dystrophy]] (an inherited progressive primary muscle disease) and connective tissue disorders like [[Polymyositis]] and [[Dermatomyositis]].

## Pathogenesis
The core mechanism of atrophy involves an imbalance between *protein synthesis* and *protein degradation*.

*   **In Cachexia:**
    *   Chronic overproduction of inflammatory cytokines, particularly Tumor Necrosis Factor (TNF), is responsible for appetite suppression and lipid depletion.
    *   These cytokines exert a direct effect on skeletal muscle cells by increasing the degradation of major structural proteins, such as myosin heavy chain.
    *   The degradation is carried out through signaling pathways that lead to the ubiquitination of target proteins, which are then broken down via the [[ubiquitin-proteasome pathway]].
*   **In Primary Myopathies:**
    *   Pathologic changes feature segmental necrosis, where a portion of the myocyte is destroyed.
    *   This is followed by myophagocytosis and the eventual replacement of the degenerated muscle fibers by [[Alveolar-Capillary Membrane|collagen]] and adipose tissue.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of cachexia-induced skeletal muscle atrophy, depicting the release of Tumor Necrosis Factor, activation of the ubiquitin-proteasome pathway, and subsequent degradation of myosin heavy chains

## Clinical Features
*   The defining clinical manifestations are a combination of muscular weakness and reduced muscle bulk.
*   In neurogenic atrophy, such as in [[Amyotrophic Lateral Sclerosis]] (ALS), the muscle wasting is accompanied by characteristic fasciculations of the muscles.
*   In cachexia, muscle loss is heavily associated with severe weight loss, fatigue, and systemic symptoms of the underlying malignancy or chronic infection.

## Summary of Skeletal Muscle Atrophy

| Type of Atrophy | Primary Cause / Defect | Key Pathological Mechanism | Clinical Examples |
| :--- | :--- | :--- | :--- |
| **Neurogenic Atrophy** | Loss of innervation | Degeneration of motor neuron or axon affecting Type I and II fibres | Amyotrophic Lateral Sclerosis, Nerve trauma |
| **Nutritional Atrophy** | Severe calorie/protein lack | Utilization of muscle protein as an energy source | Marasmus |
| **Cachectic Atrophy** | Cytokine-mediated | Increased protein degradation via the ubiquitin-proteasome pathway | Cancer, AIDS |
| **Myopathic Atrophy** | Intrinsic muscle disease | Segmental necrosis and replacement by collagen and fat | Muscular Dystrophy, Polymyositis |

## Mnemonic
To easily recall the major causes of Skeletal Muscle Atrophy, remember the acronym **MIND**:
*   **M**yopathic (e.g., Muscular Dystrophy)
*   **I**nflammatory/Infectious (e.g., Cachexia in cancer or AIDS)
*   **N**eurogenic (e.g., Amyotrophic Lateral Sclerosis)
*   **D**ietary/Deprivation (e.g., Marasmus)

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

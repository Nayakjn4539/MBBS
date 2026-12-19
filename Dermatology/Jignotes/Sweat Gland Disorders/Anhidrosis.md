---
status: pending
tags: []
subject: Dermatology
topic: Sweat Gland Disorders
up: 198
---


# Anhidrosis and Hypohidrosis

Anhidrosis is the complete absence of sweat production, whereas hypohidrosis refers to a diminished or abnormally reduced reduction in sweat secretion. Because the [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]] are the primary cooling mechanism for the body, an inability to sweat properly can lead to severe thermoregulatory dysfunction.

### Pathophysiology and Mechanisms
The failure to produce [[sweat]] can occur at multiple levels:
*   **Central or Neuropathic:** Failure of the [[autonomic nervous system]] or peripheral nerves to stimulate the gland.
*   **Structural:** Physical destruction, atrophy, or congenital absence of the eccrine sweat glands or hair follicles.
*   **Obstructive:** Blockage of the eccrine sweat duct preventing sweat from reaching the skin surface.

### Etiology and Clinical Associations

**1. Structural and Dermatologic Disorders (Destruction of Glands)**
*   **Systemic Scleroderma:** Extensive dermal fibrosis leads to the progressive degeneration of skin appendages. This process results in localized [[Alopecia Areata|alopecia]] (hair loss) and anhidrosis over the fibrotic plaques. 
*   **[[Leprosy\|Hansen's Disease]] ([[Leprosy]]):** Granulomatous inflammation and subsequent nerve/appendage destruction cause classic atrophic, hypopigmented macules or plaques. These localized lesions classically present with a complete loss of sensation, hair, and [[Sweating Mechanism|sweating]].

**2. Obstructive Disorders**
*   **Miliaria Profunda:** Caused by the deep obstruction of the eccrine sweat duct at the level of the dermoepidermal junction. When lesions are widespread, numerous eccrine glands are rendered functionless.
*   **Tropical Anhidrotic Asthenia:** A severe complication of widespread miliaria profunda. The impaired cooling action of sweat makes patients highly susceptible to heat illness. It clinically manifests with marked weakness, [[Common Respiratory symptoms#Dyspnea|dyspnea]], [[tachycardia]], and hyperpyrexia upon heat exposure.

**3. Neurological and Autonomic Dysfunction**
*   **Ross Syndrome:** A rare autonomic neuropathy characterized by a classic clinical triad: anhidrosis, Holmes-Adie pupil (tonic pupil), and absent deep tendon reflexes (areflexia). Anhidrosis can frequently be the first presenting sign.
*   **[[Sciatic Nerve Injury]]:** Peripheral nerve trauma (e.g., from improper intramuscular injections or hip surgery complications) can cause isolated autonomic failure, resulting in sensory loss and an absence of sweating strictly over the distribution of the affected sciatic nerve branches.
*   **Autoimmune Ganglionopathy:** The presence of ganglionic antibodies interrupts normal cholinergic autonomic transmission to the sweat glands.

**4. Genetic and Congenital Syndromes**
*   **Hypohidrotic Ectodermal Dysplasia:** A genodermatosis resulting in the abnormal development of ectodermal structures. It is classically associated with sparse hair, abnormal/missing teeth, and absent or severely reduced eccrine sweat glands.

**5. Acquired and Idiopathic Causes**
*   **Acquired Idiopathic Generalized Anhidrosis (AIGA):** A rare condition featuring generalized loss of sweating in the absence of any identifiable neurological, structural, or systemic cause.
*   **Drug-Induced Hypohidrosis:** Various systemic medications, particularly those with anticholinergic properties, can block the cholinergic receptors on eccrine glands, temporarily halting sweat secretion.

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for localized versus generalized anhidrosis, breaking down etiologies into structural, neuropathic, obstructive, and idiopathic causes

### Summary Classification Table

| Mechanism | Clinical Examples / Associated Conditions |
| :--- | :--- |
| **Neuropathic / Autonomic** | Ross syndrome, Sciatic nerve injury, Autoimmune ganglionopathy |
| **Structural / Glandular Destruction** | Systemic scleroderma, Hansen's disease |
| **Ductal Obstruction** | Miliaria profunda (leading to Tropical anhidrotic asthenia) |
| **Congenital / Genetic** | Hypohidrotic ectodermal dysplasia |
| **Idiopathic / Iatrogenic** | Acquired idiopathic generalized anhidrosis, Drug-induced hypohidrosis |

### Mnemonic for Causes of Anhidrosis
Use the mnemonic **HARD SWEAT** to remember the broad differential diagnosis:
*   **H**ansen's disease (Leprosy)
*   **A**utonomic neuropathy (Ross syndrome, Autoimmune ganglionopathy)
*   **R**heumatologic disease (Systemic scleroderma)
*   **D**rugs (Anticholinergics)
*   **S**weat duct obstruction (Miliaria profunda)
*   **W**idespread idiopathic (Acquired idiopathic generalized anhidrosis)
*   **E**ctodermal dysplasia (Hypohidrotic ectodermal dysplasia)
*   **A**sthenia (Tropical anhidrotic asthenia)
*   **T**rauma to peripheral nerves (Sciatic nerve injury)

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

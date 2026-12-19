---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 833
---
# Hypothalamo-Pituitary Circulation

The physiological connection between the Hypothalamus and the [[pituitary gland]] (hypophysis) is crucial for the integration of the nervous and endocrine systems. The circulation and communication pathways differ significantly between the anterior pituitary (adenohypophysis) and the posterior pituitary (neurohypophysis). 

> [!warning] Diagram Alert
> Diagram illustrating the hypothalamo-pituitary axis, showing the primary capillary plexus in the median eminence, the long portal veins traveling down the infundibular stalk, and the secondary capillary plexus in the anterior pituitary, alongside the neural tract extending to the posterior pituitary.
![Hypophyseal portal system](https://teachmeanatomy.info/wp-content/uploads/The-Hypothalamo-hypophysial-Portal-System.jpg)
#### 1. The [[Hypothalamo-Hypophyseal Portal System]] (Anterior Pituitary)
The anterior pituitary receives almost all of its blood supply through a specialized vascular arrangement known as the hypophysial portal system. This is a "true portal system" because it begins and ends in a capillary bed without first going through the heart.

**Anatomy and Pathway:**
*   **Arterial Supply:** Arterial twigs arising from the internal carotid arteries and the circle of Willis penetrate the ventral surface of the hypothalamus.
*   **Primary Capillary Plexus:** These arteries form a network of fenestrated capillaries located in the median eminence (the lowest portion of the hypothalamus) and the tuber cinereum. 
*   **Portal Hypophysial Vessels:** Blood from the primary plexus drains into small sinusoidal vessels that travel downward along the pituitary stalk (infundibulum).
*   **Secondary Capillary Plexus:** Once the portal vessels reach the anterior pituitary, they branch again to form an extensive network of sinusoidal capillaries bathing the anterior pituitary endocrine cells (e.g., [[somatotropes]], [[lactotropes]], [[corticotropes]]).

**Physiological Significance:**
*   **Direct Delivery of Neurohormones:** Specialized parvicellular neurons in the hypothalamus synthesize releasing hormones and inhibiting hormones. These are secreted directly into the median eminence and rapidly transported via the portal vessels to the anterior pituitary.
*   **High Concentration:** This vascular link ensures that minute quantities of hypothalamic hormones reach their target cells in high concentrations without being diluted in the systemic circulation. 
*   **Outside the Blood-Brain Barrier:** The capillaries of the median eminence are highly permeable and lie outside the blood-brain barrier, allowing them to efficiently absorb neurosecretions and monitor systemic chemical changes.

#### 2. The [[Hypothalamo-Hypophyseal Tract]] (Posterior Pituitary)
Unlike the anterior lobe, the posterior pituitary does not rely on a portal vascular system for its hypothalamic signals. Instead, the connection is entirely neural, though it terminates in a rich vascular bed for systemic hormone delivery.

**Anatomy and Pathway:**
*   **[[Magnocellular Neurons]]:** Large neuronal cell bodies located in the supraoptic nucleus and paraventricular nucleus of the hypothalamus synthesize the hormones [[antidiuretic hormone]] (ADH/vasopressin) and [[oxytocin]].
*   **Axonal Transport:** Unmyelinated axons from these neurons form the hypothalamo-hypophyseal tract, passing straight down the pituitary stalk to terminate in the pars nervosa.
*   **Systemic Release:** The axon terminals (containing secretory granules called [[Herring bodies]]) end directly on the surfaces of a dense, fenestrated capillary bed in the posterior pituitary. Upon neural stimulation, the hormones are exocytosed into this capillary bed and carried into the general systemic circulation. 

#### Comparison of Hypothalamo-Pituitary Connections

| Feature                        | Anterior Pituitary (Adenohypophysis)                                          | Posterior Pituitary (Neurohypophysis)                           |
| :----------------------------- | :---------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| **Origin of Tissue**           | Epithelial (Rathke's pouch)                                                   | Neural (evagination of hypothalamus)                            |
| **Connection to Hypothalamus** | Vascular (Hypophysial Portal System)<br>Hypothalamo-hypophyseal portal system | Neural ([[Hypothalamo-hypophyseal tract]])                      |
| **Source of Hormones**         | Synthesized directly by anterior pituitary cells                              | Synthesized in the hypothalamus, stored in posterior pituitary  |
| **Hypothalamic Control**       | Regulated by releasing hormones and inhibiting hormones via portal blood      | Regulated by direct action potentials from hypothalamic neurons |
| **Origin of Output**     | Parvocellular neurons to the median eminence   | [[Magnocellular neurons]] (Supraoptic nuclei and Paraventricular nuclei) |
| **Substances Delivered** | Releasing/Inhibiting hormones (e.g., TRH, CRH) | [[Antidiuretic hormone]] (ADH) and [[Oxytocin]]                          |
### Hypothalamic Hormones Transported
The portal system selectively transports the following key hypothalamic releasing and inhibitory hormones:
* **[[Thyrotropin-releasing hormone]] (TRH)**
* **[[Corticotropin-releasing hormone]] (CRH)**
* **[[Gonadotropin-releasing hormone]] (GnRH)**
* **[[Growth hormone-releasing hormone]] (GHRH)**
* **Growth hormone-inhibiting hormone** (also known as **[[Somatostatin]]**)
* **[[Prolactin-inhibiting hormone]]** (PIH, also known as **[[Dopamine Precursor - Levodopa|Dopamine]]**)
### Applied Physiology: Pituitary Stalk Transection 
Because of the distinct anatomy of the hypothalamo-pituitary axis, trauma, surgery, or large tumors compressing the pituitary stalk yield specific endocrinological consequences. 

*   **Anterior Pituitary Failure:** Functional isolation or severing of the portal vessels prevents hypothalamic releasing hormones from reaching the pars distalis. This results in a rapid decline in the secretion of most anterior pituitary tropic hormones (e.g., [[Growth Hormone]], [[Thyroid-Stimulating Hormone|TSH]], [[Adrenocorticotropic Hormone|ACTH]], [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]], [[Follicle-Stimulating Hormone|FSH]]).
*   **Prolactin Elevation:** Interestingly, [[prolactin]] secretion *increases* following stalk transection. This occurs because prolactin is under chronic inhibitory control by hypothalamic [[Dopamine Precursor - Levodopa|dopamine]] (Prolactin-Inhibiting Hormone). Loss of the portal blood supply removes this inhibition.
*   **Posterior Pituitary Function:** Severing the neural tract may initially cause a drop in ADH and oxytocin (potentially leading to transient [[diabetes insipidus]]). However, the proximal severed ends of the neurons in the hypothalamus can eventually reorganize and resume releasing hormones directly into systemic capillaries, often allowing partial or complete recovery of function over weeks.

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

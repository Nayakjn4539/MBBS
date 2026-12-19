---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1498
---

# Lingual Papillae

### Anatomy and Physiology of Lingual Papillae

The human tongue is covered in small, elevated projections known as lingual papillae, which house the [[taste buds]] responsible for the sense of gustation. Humans possess between 3,000 and 10,000 taste buds, depending on age and individual variation. 

There are four primary types of lingual papillae, three of which contain taste buds and are integral to the physiology of taste.

> [!warning] Diagram Alert
> Topographic map of the human tongue illustrating the anatomical distribution of Fungiform, Foliate, Circumvallate, and Filiform papillae

#### 1. Fungiform Papillae
*   **Structure:** Small, rounded, mushroom-like structures. 
*   **Location:** Located primarily at the tip and along the anterior edges of the anterior two-thirds of the [[tongue]].
*   **Taste Bud Distribution:** Each papilla contains up to five taste buds, which are located strategically at the *top* (apical surface) of the structure.
*   **Innervation:** Sensory innervation for taste is supplied by the chorda tympani, a branch of the [[Facial nerve]] (CN VII).

#### 2. Circumvallate Papillae
*   **Structure:** Large, prominent, dome-shaped structures surrounded by a distinct circular trough or moat.
*   **Location:** Arranged in a V-shaped line (the sulcus terminalis) across the posterior third of the dorsum of the tongue.
*   **Taste Bud Distribution:** Each papilla contains up to 100 taste buds, which are located along the *sides* (walls) of the troughs.
*   **Innervation:** Sensory innervation is supplied by the [[Glossopharyngeal nerve]] (CN IX).

#### 3. Foliate Papillae
*   **Structure:** Ridge-like folds.
*   **Location:** Located along the lateral surfaces and posterior edges of the tongue (at the edge of the V-shape).
*   **Taste Bud Distribution:** Like circumvallate papillae, they house up to 100 taste buds located along the *sides* of the papillae.
*   **Innervation:** Sensation is primarily carried by the Glossopharyngeal nerve (CN IX).

#### 4. Filiform Papillae (Non-Gustatory)
*   **Structure:** Small, conical, threadlike structures.
*   **Location:** Cover the entire dorsum of the tongue.
*   **Function:** They **do not contain taste buds** and play no role in gustation. Instead, they provide friction for food manipulation during [[mastication]] and house tactile receptors.

---

### Comparison of Gustatory Papillae

| Feature | Fungiform Papillae | Circumvallate Papillae | Foliate Papillae |
| :--- | :--- | :--- | :--- |
| **Shape** | Mushroom-like | Dome-shaped with surrounding trough | Ridge-like folds |
| **Location** | Tip and anterior edges of tongue | Posterior third, arranged in a V-shape | Lateral edges, posterior tongue |
| **Taste Bud Count** | Up to 5 per papilla | Up to 100 per papilla | Up to 100 per papilla |
| **Taste Bud Position** | Top (apical surface) | Sides (walls of the trough) | Sides of the folds |
| **Cranial Nerve** | Facial nerve (CN VII) | Glossopharyngeal nerve (CN IX) | Glossopharyngeal nerve (CN IX) |

---

### Structure of a Taste Bud

The taste bud is the functional receptor organ of gustation. It is an oval-shaped, multicellular structure approximately 70 µm high and 50 µm in diameter.

> [!warning] Diagram Alert
> Histological cross-section of a taste bud showing basal cells, supporting cells, gustatory receptor cells with apical microvilli extending into the taste pore, and afferent nerve fibers

*   **Cellular Composition:** Each bud contains 50 to 100 cells, including Basal cells, Supporting cells (sustentacular cells), and Gustatory receptor cells (classified as Type I/dark cells, Type II/light cells, and Type III/intermediate cells).
*   **Taste Pore and Microvilli:** The apical ends of the taste cells feature [[microvilli]] (also known as taste hairs) that project into a small opening called the taste pore. Tastants dissolved in saliva interact directly with receptors on these microvilli.
*   **Cell Turnover:** Gustatory receptor cells undergo constant regeneration. They have a short lifespan of approximately 10 days and are continually replenished by the differentiation and proliferation of the surrounding Basal cells.
*   **Neural Connectivity:** At their basal end, receptor cells form synapses with the nerve endings of afferent sensory neurons. One afferent fiber may innervate multiple taste buds, and one taste bud is innervated by multiple fibers. 

---

### Sensory Innervation and Taste Pathways

The transmission of taste signals depends on the anatomical location of the taste buds:
1.  **Anterior Two-Thirds of Tongue:** Impulses from fungiform papillae travel via the chorda tympani branch of the Facial nerve (CN VII).
2.  **Posterior One-Third of Tongue:** Impulses from circumvallate papillae and foliate papillae travel via the Glossopharyngeal nerve (CN IX).
3.  **Extralingual Areas (Pharynx, Palate, Epiglottis):** Sensation is carried by the Vagus nerve (CN X).

All taste fibers unite in the medulla oblongata at the gustatory portion of the nucleus of the tractus solitarius (NTS). From there, second-order neurons ascend to the [[ventral posteromedial nucleus]] of the [[thalamus]], and third-order neurons project to the [[gustatory cortex]] (anterior insula and frontal operculum) for conscious perception.

> **Mnemonic for Cranial Nerves of Taste:** 
> **"Face the Glossy Vagus"**
> *   **Face** = Facial nerve (VII) -> Anterior 2/3
> *   **Glossy** = Glossopharyngeal nerve (IX) -> Posterior 1/3
> *   **Vagus** = Vagus nerve (X) -> Epiglottis and back of throat

---

### Clinical and Applied Physiology

*   **Supertasters:** Approximately 25% of the population has a heightened sensitivity to taste, particularly bitter tastes. This physiological phenomenon is often linked to an unusually high density of fungiform papillae on the dorsum of the tongue.
*   **[[Ageusia]] and Hypogeusia:** The total absence or diminished sensitivity of taste. These conditions can result from cranial nerve damage (e.g., Bell palsy, vestibular schwannoma), neurological disorders, drug side effects, or simple aging as the overall number of taste buds degenerates after age 45.
*   **Trophic Effect of Nerves:** The integrity of the taste buds relies on intact nerve fibers. If a sensory nerve (e.g., chorda tympani) is severed, the innervated taste buds degenerate. When the nerve regenerates, new taste buds are formed, indicating that nerve terminals release growth factors exerting a trophic effect on the epithelium.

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

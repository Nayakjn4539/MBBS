---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1274
---

# Striosomes and Matrix

The sources provide extensive information on the basal ganglia, including the role of the striatum (caudate nucleus and putamen) in the direct and indirect motor pathways, but they do not contain relevant information regarding its specific neurochemical compartmentalization into striosomes and the matrix. Therefore, the following detailed explanation includes information from outside of the given sources, and you may want to independently verify that information.

In the mammalian brain, the striatum is not a homogenous structure. Histological and neurochemical staining reveals that the medium spiny neurons of the striatum are organized into two distinct, highly complex compartments: the matrix and the striosomes (also known as patches). 

**The Matrix**
The matrix makes up the vast majority (approximately 80% to 85%) of the striatal volume. 
*   **Neurochemistry:** The matrix is historically defined by its heavy staining for the enzyme acetylcholinesterase (AChE). It is also rich in the calcium-binding protein calbindin, as well as somatostatin and enkephalin.
*   **Connections:** The matrix receives widespread excitatory inputs primarily from the superficial layers of the sensorimotor and association cortices. The neurons within the matrix project mainly to the internal and external segments of the globus pallidus and the substantia nigra pars reticulata. 
*   **Function:** Because of its sensorimotor cortical inputs and its output to the classic basal ganglia pathways (the direct and indirect pathways), the matrix is primarily involved in the execution of voluntary motor control, spatial processing, and habitual behaviors.

**The Striosomes (Patches)**
Striosomes are labyrinthine, discrete islands of tissue dispersed throughout the surrounding matrix, making up the remaining 15% to 20% of the striatum.
*   **Neurochemistry:** Unlike the matrix, striosomes are AChE-poor. Instead, they are characterized by high densities of mu-opioid receptors, substance P, and limbic system-associated membrane protein (LAMP).
*   **Connections:** Striosomes receive highly specific inputs from deep cortical layers of the limbic system, including the prefrontal cortex, orbitofrontal cortex, and anterior cingulate cortex, as well as the amygdala. They project predominantly to the dopamine-producing neurons of the substantia nigra pars compacta.
*   **Function:** Given their connections to the limbic system and the dopaminergic centers of the brain stem, striosomes are heavily involved in reward-based learning, motivation, and the emotional evaluation of actions. 

Together, this dual-compartment organization allows the basal ganglia to simultaneously process emotional and reward-related information (via the striosomes) and coordinate corresponding sensorimotor execution (via the matrix), effectively bridging motivation with physical action.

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

---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 790
---

# Transverse Arch

# Transverse Arches of the Foot

The human foot possesses a series of arches that provide an elastic spring mechanism for efficient weight-bearing, standing, walking, jumping, and running. Among these are the transverse arches, which run in the coronal plane across the foot. They are divided anatomically into the anterior transverse arch and the posterior transverse arch.

> [!warning] Diagram Alert
> coronal section of the foot illustrating the complete anterior transverse arch and the incomplete half-dome of the posterior transverse arch

## 1. Anterior Transverse Arch
The anterior transverse arch is located at the distal aspect of the forefoot. 

*   **Formation/Bones:** It is formed by the heads of the 1st to 5th [[metatarsals]].
*   **Key Features:** It is a **complete arch**. The bones involved have a characteristic *round-shaped* bony factor. 
*   **Biomechanics:** During weight-bearing activities, the heads of the metatarsals flatten out against the ground.
*   **Muscular and Ligamentous Supports:**
    *   **Tie beams:** The primary tie beams are the transverse head of the [[adductor hallucis]] muscle (which actively holds the metatarsal heads together) and the deep transverse metatarsal ligaments.
    *   **Intersegmental ties:** Supported by the dorsal interosseous muscles.

## 2. Posterior Transverse Arch
The posterior transverse arch is situated more proximally in the midfoot and hindfoot region.

*   **Formation/Bones:** It is formed by the navicular, the three cuneiform bones, and the bases and shafts of the metatarsals.
*   **Key Features:** It is an **incomplete arch** forming a half-dome that is raised medially. The arch only becomes a complete dome functionally when both feet are placed close together side-by-side. The bones involved exhibit a *wedge-shaped* bony factor.
*   **Muscular and Ligamentous Supports:**
    *   **Tie beams:** Maintained by the flexor hallucis brevis muscle, alongside the robust intertarsal and tarsometatarsal ligaments.
    *   **Intersegmental ties:** Supported by the dorsal interosseous muscles.

***Mnemonic for bones of the Posterior Transverse Arch:*** 
**N**ever **C**all **B**ad **M**ice (* **N**avicular, **C**uneiforms, **B**ases & shafts of **M**etatarsals*).

## Comparison of Anterior and Posterior Transverse Arches

| Feature | Anterior Transverse Arch | Posterior Transverse Arch |
| :--- | :--- | :--- |
| **Formation (Bones)** | Heads of 1st to 5th metatarsals | Navicular, 3 cuneiforms, bases and shafts of metatarsals |
| **Structural Type** | Complete arch | Incomplete arch (half-dome raised medially) |
| **Bony Factor** | Round-shaped | Wedge-shaped |
| **Intersegmental Ties** | Dorsal interosseous muscles | Dorsal interosseous muscles |
| **Tie Beams** | Adductor hallucis (transverse head), Deep transverse metatarsal ligaments | Flexor hallucis brevis, Intertarsal and tarsometatarsal ligaments |

## Clinical Anatomy
*   **Pes Planus (Flat Foot):** The absence or collapse of the arches of the foot leads to a condition known as flat foot. When the transverse and longitudinal arches collapse, the foot loses its resilience and shock-absorbing spring mechanism, leading to a clumsy, shuffling gait and increased susceptibility to foot and lower limb pain.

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

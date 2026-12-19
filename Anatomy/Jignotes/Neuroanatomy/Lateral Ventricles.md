---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 987
---
# Lateral Ventricles

The lateral ventricles are two irregular, C-shaped cavities situated within each cerebral hemisphere. They represent the cavities of the telencephalon and contain cerebrospinal fluid (CSF) secreted by the choroid plexus. Each ventricle wraps itself around the diencephalon and basal nuclei.

### General Features and Openings
*   **Location:** One inside each cerebral hemisphere.
*   **Shape:** Roughly C-shaped, wrapping around the thalamus, lentiform nucleus, and caudate nucleus. 
*   **Communication:** Each lateral ventricle communicates with the third ventricle via the Interventricular foramen of Monro. 

> [!warning] Diagram Alert
> C-shaped lateral ventricle with its anterior posterior and inferior horns within the cerebral hemisphere

---

### Subdivisions (Parts and Horns)
Each lateral ventricle is divided into four main parts corresponding to the lobes of the cerebral hemisphere they occupy:
1.  **Central Part (Body):** Occupies the parietal lobe.
2.  **Anterior Horn:** Extends into the frontal lobe.
3.  **Posterior Horn:** Extends into the occipital lobe.
4.  **Inferior Horn:** Extends into the temporal lobe (the largest horn).

---

### Boundaries and Relations

#### 1. Central Part (Body)
The central part extends from the interventricular foramen anteriorly to the splenium of the [[Corpus callosum]] posteriorly.

| Boundary | Anatomical Structures Involved |
| :--- | :--- |
| **Roof** | Undersurface of the trunk of the corpus callosum. |
| **Floor** | From lateral to medial: Body of the [[Caudate nucleus]], Stria terminalis, Thalamostriate vein, Lateral portion of the upper surface of the thalamus, Choroid plexus, and the upper surface of the symmetric half of the body of the fornix. |
| **Medial Wall** | Septum pellucidum and the body of the fornix. |

> **Mnemonic for the Floor of the Central Part (Lateral to Medial):**
> * "**C**an **S**tudents **T**ruly **T**hink **C**learly **F**orever?"
> * **C**audate nucleus (body)
> * **S**tria terminalis
> * **T**halamostriate vein
> * **T**halamus
> * **C**horoid plexus
> * **F**ornix

#### 2. Anterior Horn
The anterior horn is triangular in cross-section. It lies anterior to the Interventricular foramen of Monro and extends directly into the frontal lobe.

| Boundary | Anatomical Structures Involved |
| :--- | :--- |
| **Roof** | Anterior part of the trunk of the corpus callosum. |
| **Floor** | Head of the caudate nucleus. |
| **Anterior Wall** | Posterior surface of the genu and the rostrum of the corpus callosum. |
| **Medial Wall** | Septum pellucidum and the anterior column of the fornix. |

#### 3. Posterior Horn
The posterior horn extends backward into the occipital lobe. 

| Boundary | Anatomical Structures Involved |
| :--- | :--- |
| **Roof and Lateral Wall** | Tapetum (fibers of the corpus callosum) and optic radiation. |
| **Medial Wall** | Exhibits two distinct elevations: <br>1. *Bulb of the posterior horn* (upper elevation formed by the forceps major). <br>2. *Calcar avis* (lower elevation produced by the calcarine sulcus). |

#### 4. Inferior Horn
The inferior horn is the largest horn. It begins at the junction of the central part and the posterior horn, curving downward and forward into the temporal lobe.

| Boundary | Anatomical Structures Involved |
| :--- | :--- |
| **Roof and Lateral Wall** | Tapetum, tail of the caudate nucleus, stria terminalis, and the amygdaloid body (at the anterior end). |
| **Floor** | 1. *Collateral eminence* (raised by the collateral sulcus laterally). <br>2. *[[Hippocampus]]* (medially). <br>3. *Fimbria* (lying medially to the hippocampus). |

> [!warning] Diagram Alert
> coronal section of the brain showing the boundaries of the central part and inferior horn of the lateral ventricle

---

### The Choroid Fissure
The choroid fissure is a narrow gap through which the choroid plexus invaginates into the lateral ventricle. 
*   *In the central part:* The gap lies between the edge of the fornix and the upper surface of the thalamus.
*   *In the inferior horn:* The line of ependymal invagination by the choroid plexus lies between the stria terminalis and the fimbria.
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

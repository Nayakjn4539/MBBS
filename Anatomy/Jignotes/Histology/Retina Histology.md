---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 153
---

# Retina Histology

### General Topographical Features
The [[retina]] is the innermost, photosensitive coat of the eyeball that forms the neural portion of the visual system. It extends from the [[optic disc]] to the ora serrata and presents three distinct topographical landmarks:
*   **Optic disc (Optic papilla):** The spot where the [[optic nerve]] leaves the eyeball. It lacks photoreceptors and is consequently known as the blind spot. 
*   **Fovea centralis:** A depressed region located 2.5 mm lateral to the optic disc. It is responsible for acute vision and contains only cones. 
*   **[[Macula]]:** A broad area of yellow pigmentation that completely surrounds the fovea centralis.

### The 10 Layers of the Retina
Histologically, the retina is divided into ten distinct layers, arranged from the outermost surface (adjacent to the choroid) to the innermost surface (adjacent to the vitreous body). 

> [!warning] Diagram Alert
> cross section of the ten layers of the retina from choroid to vitreous body

**Mnemonic to remember the 10 layers (Outside to Inside):**
***R**onald **R**eagan **E**ats **O**nly **O**rganic **I**cecream **I**n **G**ermany, **O**r **I**taly.*
(**R**PE, **R**ods/Cones, **E**xternal Limiting, **O**uter Nuclear, **O**uter Plexiform, **I**nner Nuclear, **I**nner Plexiform, **G**anglion Cells, **O**ptic Nerve Fibers, **I**nternal Limiting).

#### 1. Retinal Pigmented Epithelium (RPE)
*   It is the outermost layer consisting of a single layer of low cuboidal cells containing [[melanin]] pigment.
*   It is separated from the vascular choroid by Bruch's membrane.
*   **Functions:** Absorbs scattered light, prevents light reflection, forms a major component of the blood-retinal barrier, and phagocytoses shed discs from photoreceptors.

#### 2. Layer of Rods and Cones
*   Contains the outer and inner segments of the photoreceptor cells.
*   **Rods (~120 million):** Contain the pigment rhodopsin (visual purple) and are specialized for scotopic vision (dim light).
*   **Cones (~6 million):** Contain the pigment iodopsin and are specialized for photopic vision (bright light) and color vision.

#### 3. External Limiting Membrane (ELM)
*   A sieve-like layer formed by the apical boundaries and zonula adherens junctions of the Müller cells.
*   It separates the inner segments of the rods and cones from the outer nuclear layer.

#### 4. Outer Nuclear Layer (ONL)
*   A dense layer that consists solely of the cell bodies and nuclei of the rods and cones.

#### 5. Outer Plexiform Layer (OPL)
*   The synaptic zone where the expanded terminals of photoreceptors (spherule in rods, pedicle in cones) synapse with the dendrites of bipolar cells and horizontal cells.

#### 6. Inner Nuclear Layer (INL)
*   Contains the nuclei of four types of cells: bipolar cells, horizontal cells, amacrine cells, and Müller cells.
*   Bipolar cells act as the primary conducting neurons passing signals from photoreceptors to ganglion cells.

#### 7. Inner Plexiform Layer (IPL)
*   The second synaptic zone where the axons of bipolar cells synapse with the dendrites of ganglion cells and amacrine cells.

#### 8. Ganglion Cell Layer (GCL)
*   Consists of the cell bodies of multipolar neurons known as ganglion cells.
*   In the fovea centralis, a single ganglion cell synapses with a single bipolar neuron, whereas in the peripheral retina, one ganglion cell may synapse with hundreds.

#### 9. Layer of Optic Nerve Fibers
*   Composed of the non-myelinated axons of the ganglion cells running toward the optic disc.
*   These axons become myelinated only after leaving the eyeball to form the optic nerve.

#### 10. Internal Limiting Membrane (ILM)
*   Formed by the expanded basal ends and basal lamina of the Müller cells.
*   It serves as the innermost boundary of the retina, separating it from the vitreous body.

### Blood Supply of the Retina
The retina possesses a dual blood supply originating from its embryological development:
*   The outer five layers are avascular and receive their nutrition via diffusion from the choroidal arteries (via the choriocapillaris).
*   The inner five neural layers are supplied directly by the central artery of retina, which is a strict end-artery. Blockage leads to sudden blindness.

### Major Cell Types in the Retina
| Cell Category | Specific Cell Types | Primary Functions |
| :--- | :--- | :--- |
| **Photoreceptor Cells** | Rods, Cones | Light and color detection, initiation of visual impulse. |
| **Conducting Cells** | Bipolar cells, Ganglion cells | Transmit signals from photoreceptors to the optic nerve. |
| **Association Cells** | Horizontal cells, Amacrine cells | Modulate and integrate synaptic transmission horizontally across the retina. |
| **Supporting Cells** | Müller cells, Astrocytes, Microglia | Provide structural, physical, and metabolic support. Müller cells span across the retinal thickness. |

### Applied Anatomy & Clinical Pathology
*   **[[Retinal Detachment]]:** Developmentally, the retina arises from the two layers of the optic cup. Detachment occurs between the retinal pigmented epithelium (outer layer of optic cup) and the neural retina (inner layer of optic cup). It frequently occurs in patients with high myopia, leading to blindness if untreated.
*   **[[Diabetic Retinopathy]]:** A complication of diabetes mellitus. Nonproliferative retinopathy exhibits thickening of the capillary basement membrane, while proliferative retinopathy involves pathological neovascularization of the retina.
*   **[[Retinoblastoma]]:** The most common primary intraocular tumor of childhood, arising from primitive retinal neurons.
*   **Macular Pucker (Epiretinal membrane):** In older individuals, a semi-translucent membrane consisting of macrophages and fibroblasts can form on the inner surface of the retina, causing blurring of vision.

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

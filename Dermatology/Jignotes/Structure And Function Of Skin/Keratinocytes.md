---
status: Done
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 1.1
Date: 2026-03-05
Time: 09:34
video link:
---
# Keratinocytes
Keratinocytes (also known as squamous cells) are the principal and ==most abundant cells of the epidermis==, comprising approximately 90% of the epidermal cell population. They are derived from the embryonic ectoderm and are primarily responsible for maintaining the structural integrity and barrier function of the skin.

>[!Warning] Diagram alert: 
>Cross-section of the epidermis showing the maturation of keratinocytes from the stratum basale to the stratum corneum, including their interaction with a melanocyte (epidermal melanin unit)

### Core Functions
- **Structural Support & Barrier:** They produce [[Keratinocytes|keratin]], a complex filamentous structural protein that forms the resilient surface coat of the skin, hair, and nails.
- **Immunological Role:** Keratinocytes actively participate in the skin's immune defense. They secrete a wide array of cytokines and inflammatory mediators (e.g., tumor necrosis factor-α) and express intercellular adhesion molecule 1 (ICAM-1) and major histocompatibility complex (MHC) class II molecules. They play an active role in conditions like allergic contact dermatitis.
- **Photoprotection:** Keratinocytes actively phagocytose the dendrite tips of melanocytes, thereby ingesting melanosomes. Once inside, the melanin forms a protective cap over the keratinocyte's nucleus to shield its DNA from ultraviolet (UV) radiation damage.

### Life Cycle and Keratinization (Terminal Differentiation)
Keratinocytes undergo a programmed maturation process called ==**terminal differentiation**== (or keratinization), culminating in cell death and desquamation.

Epidermal transit time The time taken for a keratinocyte to migrate from the basal layer, mature, and eventually shed from the surface is normally **28 days** (3 to 4 weeks).
- _Clinical Correlation:_ In [[psoriasis]], a hyperproliferative state drastically shortens this transit time to just **3 to 5 days**. This accelerated rate prevents normal maturation, leading to the retention of nuclei in the shedding cells (parakeratosis) and the characteristic silvery scales.

**Phases of Keratinization:**
1. **Synthetic Phase:** Within their cytoplasm, keratinocytes accumulate keratin intermediate filaments (KIF^[tough, ropelike cytoskeletal protein fibers (10–12 nm wide) found in epithelial cells that protect cells and tissues from mechanical stress]) arranged in an α-helical coiled pattern. These tonofilaments fashion into bundles that terminate at the plasma membrane in specialized attachment plates called desmosomes.
2. **Degradative Phase:** Cell organelles disappear, and the cellular contents consolidate into a mixture of filaments and amorphous envelopes. The cell's water content drops significantly from 70% to roughly 30% as it transforms into a tough, shield-like disc called a corneocyte.

### Progression Through the Epidermal Layers
As keratinocytes mature, they ascend through the epidermis, drastically changing their morphology and biochemical properties.

_Mnemonic for Epidermal Layers (Superficial to Deep):_ **C**ome **L**et's **G**et **S**un **B**urned

| Epidermal Layer        | Alternate Name       | Keratinocyte Morphology & Key Features                                                                                                                                         |
| :--------------------- | :------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Stratum Corneum**    | Horny layer          | Fully cornified, flattened, anucleated cells (corneocytes) stacked like coins. Barrier against water loss and microbes.                                                        |
| **Stratum lucidum**    | Clear layer          | Pale, translucent layer found _only_ in thick skin (palms and soles).                                                                                                          |
| **Stratum granulosum** | Granular layer       | Flat, fusiform cells. Contain _keratohyalin granules_ (profilaggrin/filaggrin) and _lamellar granules_ (Odland bodies), which secrete barrier lipids.                          |
| **Stratum spinosum**   | Prickle cell layer   | 5 to 12 layers of polyhedral cells. Prominent "spines" represent desmosomes anchoring cells together.                                                                          |
| **Stratum basale**     | Stratum germinativum | Single layer of columnar, actively dividing stem cells attached to the basement membrane. Rich in organelles (rough ER, mitochondria, ribosomes) for active protein synthesis. |

### Interactions with Other Cell Types
- **Epidermal melanin unit:** One melanocyte supplies melanin to approximately 36 neighboring keratinocytes via its dendritic processes.
- **[[Merkel cells]]:** These mechanoreceptors are located in the basal layer and have direct structural connections with adjacent keratinocytes via desmosomes.
- **[[Langerhans Cell Histiocytosis|Langerhans cells]]:** Dendritic antigen-presenting cells scattered among the keratinocytes in the stratum spinosum, operating as the skin's immunological sentinels.

### Pathological Alterations of Keratinocytes
Distinct histological terms describe abnormal states of the keratinocyte:
- **Acantholysis:** The loss of cohesion and desmosomal attachments between keratinocytes. This results in rounded, detached cells called _Tzanck cells_.
    - _Clinical Correlation:_ This is the hallmark pathogenesis of [[pemphigus vulgaris]] due to IgG autoantibodies attacking desmoglein 1 and 3.
- **Dyskeratosis:** Premature, abnormal keratinization of individual cells before they reach the stratum corneum.
    - _Clinical Correlation:_ Seen in Darier's disease as distinctive _corps ronds_ (central pyknotic nucleus with a clear halo) and _grains_. It is also seen in squamous cell carcinoma.
- **Parakeratosis:** Incomplete keratinization resulting in the retention of nuclei within the stratum corneum.
    - _Clinical Correlation:_ Typically associated with conditions of rapid epidermal turnover, such as psoriasis.
- **[[Apoptosis]] (Premature):** Programmed cell death presenting as scattered bright-red cells with pyknotic (shrunken) nuclei in H&E stains.
    - _Clinical Correlation:_ Widespread in incontinentia pigmenti and the involution of catagen hair follicles.
- **Reticular/Ballooning Degeneration:** Massive intracellular edema and swelling of keratinocytes that eventually rupture.
    - _Clinical Correlation:_ Characteristic of viral infections such as HSV and VZV.

### Genetic Defects of Keratinocytes

Specific mutations in keratin genes (which code for the structural filaments inside keratinocytes) lead to severe blistering or hyperkeratotic disorders:
- **Epidermolysis bullosa simplex (EBS):** Caused by mutations in ==**Keratin 5** and **Keratin 14**==. Because these keratins are exclusively expressed in the basal cell layer, minor mechanical trauma leads to cytolysis of basal keratinocytes and superficial blistering.
- **Epidermolytic hyperkeratosis (EHK):** Caused by mutations in ==**Keratin 1** and **Keratin 10**==. Also known as bullous congenital ichthyosiform erythroderma, it presents with generalized erythema, blistering at birth, and subsequent thick, warty, spinelike scales predominantly in flexures.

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

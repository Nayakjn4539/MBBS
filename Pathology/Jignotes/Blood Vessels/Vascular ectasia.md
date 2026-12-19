---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 384
---

# Vascular ectasia

### Overview of Vascular Ectasias

Vascular ectasias are not true neoplasms; rather, they represent non-neoplastic, localized dilations of pre-existing `blood vessels`. They form a significant category of benign developmental and acquired vascular conditions.

> [!warning] Diagram Alert
> An illustration comparing the macroscopic appearances of a Nevus Flammeus, a Spider Telangiectasia, and the leptomeningeal involvement in Sturge-Weber syndrome

There are three major clinicopathologic entities classified under `vascular ectasias`:

#### 1. Nevus Flammeus (Birthmark)

The `nevus flammeus is the most common form of `vascular ectasia.

- **Morphology:** It presents as a light pink to deep purple flat lesion, typically located on the head or neck.
- **Histology:** It is composed simply of dilated `blood vessels`.
- **Prognosis:** The vast majority of these lesions ultimately undergo spontaneous regression.

#### 2. Port Wine Stain

A port wine stain is a specific, more persistent subtype of `nevus flammeus`.

- **Clinical Course:** Unlike the common birthmark, a `port wine stain` tends to grow during childhood, persists over time, and causes the associated `skin surface to thicken.
- **Syndromic Association:** When these lesions occur in the distribution of the [[trigeminal nerve]], they can be a cutaneous marker for Sturge-Weber syndrome (also known as `encephalotrigeminal angiomatosis).

**Sturge-Weber Syndrome (Encephalotrigeminal Angiomatosis)**
This is an uncommon congenital disorder that links specific vascular anomalies with severe neurological and developmental manifestations.

- **Pathogenesis:** The majority of port wine stains (including those in `Sturge-Weber syndrome`) are caused by a somatic single-nucleotide missense mutation in the `GNAQ gene (which encodes the alpha subunit of a heterotrimeric transmembrane signaling molecule).
- **Clinical Features:**
  - Facial `port wine nevi.
  - Ipsilateral venous angiomas located in the cortical `leptomeninges.
  - `Intellectual disability.
  - [[Seizures]].
  - [[Hemiplegia]].
  - `Skull radiopacities.

> **Mnemonic for Sturge-Weber Syndrome:**
> **STURGE**
> **S** - `Seizures` / `Skull radiopacities`
> **T** - `Trigeminal nerve` distribution of port wine stain
> **U** - Unilateral hemiplegia
> **R** - `Retardation (Intellectual disability)
**G** - `GNAQ gene`somatic mutation
**E** -`Encephalotrigeminal angiomatosis`

#### 3. Spider Telangiectasia (Arterial Spider)

A `spider telangiectasia is a nonneoplastic vascular malformation that grossly resembles a spider.

- **Gross Appearance:** These are radial, often pulsatile lesions.
- **Structure:** They possess a central core (resembling a spider's body) with dilated subcutaneous arteries or `arterioles radiating outward (resembling spider legs).
- **Key Clinical Sign:** The lesion characteristically blanches when pressure is applied to its central core.

#### 4. Hereditary Haemorrhagic Telangiectasia

Also known as [[Vascular Anomalies|Osler-Weber-Rendu disease]], this condition is classified under benign developmental and acquired `vascular ectasias` and is characterized by multiple malformations of the capillaries and venules.

### Summary Table of Vascular Ectasias

| **Type of Ectasia**                        | **Key Characteristics**                                        | **Clinical Behavior & Associations**                                        |
| :----------------------------------------- | :------------------------------------------------------------- | :-------------------------------------------------------------------------- |
| **Nevus Flammeus**                         | Light pink to deep purple flat lesion, typically on head/neck. | Most spontaneously regress.                                                 |
| **Port Wine Stain**                        | Persistent type of nevus flammeus, thickens skin over time.    | Associated with `Sturge-Weber syndrome` if in `trigeminal nerve` territory. |
| **Spider Telangiectasia**                  | Central core with radiating dilated arterioles; pulsatile.     | Blanches with pressure.                                                     |
| **Hereditary Haemorrhagic Telangiectasia** | Inherited condition forming abnormal vascular connections.     | Also known as `Osler-Weber-Rendu disease`.                                  |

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

---
status: pending
tags: []
subject: Dermatology
topic: Aesthetic Procedures
up: 324
---

# Dermal Fillers and Autologous Fat Transfer

### Soft Tissue Augmentation and Dermal Fillers

Dermal fillers are widely used in aesthetic medicine to correct volume loss, rhytids, and scars. The selection of the appropriate agent depends on the depth of the defect, the desired duration of effect, and patient-specific factors.

#### Hyaluronic Acid Fillers
*   **Characteristics**: These fillers generally produce more swelling and bruising than collagen-based products.
*   **Complications**: If placed too superficially, they can cause the Tyndall effect, which manifests as a blue discoloration or visible nodule on the skin surface.
*   **Reversibility**: A major advantage of these fillers is their reversibility. If an adverse reaction, unevenness, or the Tyndall effect occurs, the product can be seamlessly dissolved using hyaluronidase injections. Alternatively, superficial nodules can be treated by making an incision with a large-gauge needle or No. 11 blade and expressing the product.

#### Collagen Fillers
*   **Examples**: Zyderm I and Zyderm II are injected into the superficial dermis, whereas Zyplast is placed in the deeper tissues.
*   **Pre-procedure**: Because these contain bovine collagen, mandatory skin testing is required prior to use to rule out hypersensitivity. 
*   **Technique**: Providers typically utilize a combination of the threading technique, fanning technique, and serial puncture injection using a 30-gauge needle. 
*   **Anesthesia**: Local anesthesia is often unnecessary as the product contains [[lidocaine]]; however, regional nerve blocks are highly recommended for sensitive patients or when injecting the lips.
*   **Clinical Pearl**: Slight overcorrection is recommended when using bovine collagen because its high water content leads to a predictable reduction in volume post-injection.

#### Calcium Hydroxylapatite
*   **Characteristics**: Composed of fine particles (25–45 µm) of material traditionally used for bone reconstruction, suspended in a gel carrier. It is radiopaque and may interfere with radiologic imaging.
*   **Mechanism of Action**: Injected into the dermal-subcutaneous junction, the particles act as a scaffolding for autologous collagen synthesis. The resulting fibrotic reaction provides soft tissue correction lasting 9 to 12 months.
*   **Indications**: FDA-approved for moderate to severe folds (such as nasolabial folds) and for HIV-associated facial lipoatrophy.
*   **Technique & Cautions**: Injected using a threading technique with a 27-gauge needle. Because injections can be painful, local anesthesia is usually employed. It should **not** be used in the lips (hypolabium) due to a high risk of forming severe nodules.

#### Permanent and Semi-Permanent Fillers

**1. Polymethylmethacrylate (PMMA)**
*   **Examples**: ArteFill, Artecoll.
*   **Characteristics**: A permanent filler containing bovine collagen (requires skin testing).
*   **Technique Pitfalls**: Precise depth placement is critical. Deep injection renders it ineffective, while superficial placement leads to prolonged erythema.
*   **Complications**: Can cause delayed foreign body granulomas and hypertrophic scarring.
*   **Treatment of Complications**: Intralesional triamcinolone or a 24-week course of oral allopurinol (600 mg/day).

**2. Silicone Oil**
*   **Product**: 1000-centistoke liquid silicone (Silikon 1000) is FDA-approved for [[retinal detachment]] but used off-label for HIV-associated facial lipoatrophy, scars, and rhytids.
*   **Technique**: To minimize the risk of complications, use a multisession, microdroplet technique—placing multiple depot injections of 0.01 mL of product into the deep dermis spaced 1–3 mm apart.
*   **Complications**: Historical use of impure/nonmedical-grade substances or large-volume injections led to severe granuloma formation and migration of implant. 

**3. Expanded Polytetrafluoroethylene (ePTFE)**
*   **Characteristics**: Placed via a small skin incision into areas like lip margins or nasolabial folds.
*   **Complications**: Subject to extrusion, migration, shrinkage, and hardening.

---

### Autologous Fat Transplantation ([[Lipotransfer]])

Autologous fat transplantation utilizes the patient's own adipocytes, making it a true grafting procedure. 

*   **Advantages**: Eliminates the risk of allergy, immunological rejection, or infectious transmission. When successful, it provides a very natural correction.
*   **Harvesting & Processing**: Fat is typically harvested from the abdomen, buttock, thigh, or knee using a liposuction cannula or syringe extraction. The fat is separated from anesthetic fluid and blood, then injected into the recipient site using a large-bore needle (16–18 gauge). Leftover fat can be frozen at −70°C for future sessions.
*   **Disadvantages**: The primary limiting factor is the variable rate of graft survival, which can lead to uneven correction. It also carries the added morbidity of a donor site wound, along with significant recipient site bruising and swelling.
*   **Indications**: Excellent for deeper defects like nasolabial folds, buccal depression, hypolabium, and deep scars. It is *not* useful for the correction of superficial rhytids.
*   **Surgical Pearl**: Multiple smaller-volume injections spaced out over two or three treatments generally yield better graft survival and aesthetic outcomes than a single, large-volume transfer.

> [!warning] Diagram Alert
> Flowchart illustrating the anatomical depth of placement for different dermal fillers, showing superficial placement for hyaluronic acid and deep dermal/subcutaneous placement for PMMA and autologous fat

---

### Summary of Injectable Agents

| Filler Category | Example Agents | Target Depth | Key Complications | Reversibility/Treatment |
| :--- | :--- | :--- | :--- | :--- |
| **[[Hyaluronic Acid]]** | Restylane, Juvederm | Mid-to-Deep Dermis | Tyndall effect, Swelling | Highly reversible with hyaluronidase |
| **Bovine Collagen** | Zyderm, Zyplast | Superficial to Deep Dermis | Allergic reaction | Irreversible (requires skin testing first) |
| **Calcium Hydroxylapatite** | Radiesse | Dermal-subcutaneous junction | Lip nodules, Radiopacity | Irreversible (Wait 9-12 months for resorption) |
| **Polymethylmethacrylate** | ArteFill | Deep Dermis | Delayed granuloma formation | Treat with intralesional triamcinolone or allopurinol |
| **Liquid Silicone** | Silikon 1000 | Deep Dermis (microdroplet technique) | Migration of implant, granuloma formation | Permanent, Surgical excision if necessary |

> **Mnemonic for Permanent Filler Complications**
> Remember: "**P**ermanent **M**aterials **C**ause **G**rief"
> * **P**MMA / **P**olytetrafluoroethylene
> * **M**igration
> * **C**ontour irregularities (Hardening/Shrinkage)
> * **G**ranulomas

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

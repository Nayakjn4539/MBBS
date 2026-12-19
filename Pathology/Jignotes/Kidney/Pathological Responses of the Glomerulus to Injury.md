---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 674
---

# Pathological Responses of the Glomerulus to Injury

### Nomenclature of Glomerular Involvement

The extent of glomerular injury within the kidney is classified using specific descriptive terminology based on light microscopy interpretation of a kidney biopsy. 

*   **Focal**: Involving **less than 50%** of the total number of glomeruli.
*   **Diffuse**: Involving **more than 50%** of the total number of glomeruli.
*   **Segmental**: Affecting only a **portion (segment)** of an individual glomerulus.
*   **Global**: Affecting the **entire** individual glomerulus.

---

### Pathogenesis of Glomerular Injury

Injury to the glomerulus is broadly mediated by either immunological or non-immunological mechanisms.

#### 1. Immunological Mechanisms (Antibody-Mediated Injury)
Immune mechanisms are the most common cause of primary glomerular diseases.
*   **In Situ Immune Complex Deposition**: Antibodies react directly with intrinsic tissue antigens or planted antigens within the glomerulus. 
    *   *Example*: Antibodies targeting the fixed intrinsic Goodpasture antigen (the noncollagenous domain of the alpha-3 chain of collagen type IV) result in anti-GBM nephritis, producing a homogeneous, diffuse, and linear pattern on [[immunofluorescence]].
*   **Circulating Immune Complex Deposition**: Antigen-antibody complexes form in the circulation and become trapped in the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]], typically yielding a granular pattern on immunofluorescence.
*   **Complement Activation**: Damage mediated directly by the [[complement system]], such as the alternate pathway or the membrane attack complex (MAC, C5b-C9) causing injury to podocytes.

#### 2. Non-Immunological Mechanisms
Non-immune causes originate outside the immune system but secondarily damage the nephrons.

> **Mnemonic:** To remember the non-immunological mechanisms, think of **HIM ID**:
> **H**aemodynamic (e.g., [[systemic hypertension]])
> **I**nherited (e.g., [[Alport syndrome]])
> **M**etabolic (e.g., [[diabetic nephropathy]])
> **I**nfectious (e.g., [[HIV  AIDS|HIV]], Hepatitis)
> **D**eposition diseases (e.g., [[amyloidosis]], cryoglobulinaemia)

---

### Major Pathological Responses of the Glomerulus

The glomerulus reacts to injury through several classic morphological patterns, heavily dependent on the exact mechanism and site of the insult.

#### A. Hypercellularity (Proliferation)
An increase in the number of cells within the glomerular tuft is a hallmark of acute inflammatory responses. 
*   **Endothelial and Mesangial Proliferation**: Seen as a diffuse increase in cellularity, often accompanied by infiltrating [[Functions of Blood|leukocytes]] (neutrophils and monocytes). 
*   *Classic Example*: [[Acute proliferative glomerulonephritis]] (e.g., post-streptococcal glomerulonephritis), which presents with diffusely enlarged and hypercellular glomeruli.

#### B. Crescent Formation
Crescents are formed by the severe proliferation of parietal epithelial cells and migrating [[macrophages]] into Bowman's space.
*   The presence of crescents indicates severe glomerular rupture and the leakage of [[Coagulation Cascade)|fibrin]] into the urinary space.
*   *Classic Example*: It is the defining histological hallmark of rapidly progressive glomerulonephritis (RPGN). 

> [!warning] Diagram Alert
> drawing of a glomerulus illustrating cellular crescents compressing the glomerular tuft inside bowmans capsule

#### C. Glomerular Basement Membrane (GBM) Thickening
Thickening of the capillary walls can occur due to the deposition of immune complexes, increased synthesis of basement membrane proteins, or the interposition of cells.
*   **"Wire Loop" Lesions**: Circumferential thickening of the capillary wall due to extensive subendothelial immune complex deposits, classically seen in [[lupus nephritis]] (diffuse proliferative type).
*   **"Spike and Dome" Appearance**: Subepithelial electron-dense deposits with intervening protrusions (spikes) of basement membrane material, characteristic of [[membranous nephropathy]].
*   **"Tram-Track" / "Double Contour" Appearance**: Splitting or duplication of the glomerular basement membrane usually resulting from mesangial cell interposition, typical of [[membranoproliferative glomerulonephritis]] (MPGN).

#### D. Hyalinization and Sclerosis
Sclerosis denotes the accumulation of extracellular matrix, leading to the obliteration of capillary lumens and eventual loss of functional renal tissue.
*   **Focal Segmental Glomerulosclerosis (FSGS)**: Characterized by sclerosis in portions of some, but not all, glomeruli.
*   **Nodular Glomerulosclerosis (Kimmelstiel-Wilson Lesions)**: Ovoid, laminated, hyaline, acellular nodules located at the periphery of the glomerulus. These are highly specific for diabetic nephropathy. 
*   **Fibrin Caps**: Brightly eosinophilic, homogeneous material appearing on the wall of peripheral capillaries, also seen in diabetic nephropathy.

---

### Characteristic Alterations by Electron Microscopy (EM)

The precise location of electron-dense deposits or cellular alterations on electron microscopy is crucial for diagnosing the specific type of glomerulopathy.

| Location / Feature | Pathological Implication / Associated Disease |
| :--- | :--- |
| **Subepithelial Deposits** | Seen as "humps" in Acute post-streptococcal glomerulonephritis. Seen as diffuse deposits in Membranous nephropathy. |
| **Subendothelial Deposits** | Seen as "wire loops" in Lupus nephritis and in Membranoproliferative glomerulonephritis (Type I). |
| **Mesangial Deposits** | Typical of [[IgA nephropathy]]. |
| **Intramembranous Deposits** | Ribbon-like dense deposits within the GBM; characteristic of [[Dense deposit disease]] (MPGN Type II). |
| **Effacement of Foot Processes** | Loss or fusion of podocyte foot processes without immune complexes; the hallmark of [[Minimal change disease]] and [[Focal segmental glomerulosclerosis]]. |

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

---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Large Intestine
up: 376
---
# Non-Infective colitides

### Classification of Non-Infective Colitides

Non-infective colitides represent a spectrum of inflammatory conditions affecting the large intestine not caused by transmissible organisms. They are primarily classified into:
1.  **Inflammatory Bowel Disease (IBD)**: [[Ulcerative Colitis]] and [[Crohn's Disease]].
2.  **Vascular Colitis**: Ischaemic Colitis.
3.  **Microscopic Colitis**: Collagenous and Lymphocytic colitis.
4.  **Miscellaneous**: Diverticular Colitis, Radiation Colitis, and Drug-induced colitis.

---

### 1. Ulcerative Colitis (UC)

**Definition and Pathology**
*   A diffuse mucosal inflammation limited to the colon and rectum.
*   **Extent:** It almost always involves the rectum ([[proctitis]]) and spreads proximally in a **continuous** fashion to involve part or the entire colon (pancalitis).
*   **Microscopy:**
    *   Inflammation is confined to the **mucosa and submucosa** (superficial).
    *   **Crypt abscesses**: Neutrophils accumulate in crypts of Lieberkühn.
    *   Goblet cell mucin is decreased.
    *   **Pseudopolyps**: Regenerative mucosal nodules found in areas of remission and relapse.
    *   Granulomas are **absent**.

**Clinical Features**
*   **Symptoms:** Bloody diarrhea with mucus (hallmark), urgency, tenesmus, and abdominal cramps.
*   **Course:** Characterized by relapses and remissions.
*   **Extraintestinal Manifestations:** [[Erythema nodosum]], [[Adnexal Tumours|pyoderma gangrenosum]], [[Anterior Uveitis|uveitis]], [[primary sclerosing cholangitis]] (PSC), and ankylosing spondylitis (HLA-B27 associated).

**Complications**
1.  **Toxic Megacolon:**
    *   Acute inflammation extends to the serosa, leading to paralysis and dilatation.
    *   **Definition:** Transverse colon diameter **>6 cm** on plain X-ray with signs of toxicity (tachycardia, fever).
    *   Precipitated by opiates, anticholinergics, or barium enema during acute attacks.
2.  **Colorectal Cancer:** Risk increases with the duration of disease (>10 years) and extent (pancalitis).
3.  **Severe Haemorrhage**.

**Investigations**
*   **Endoscopy:** Shows loss of vascular pattern, granularity, contact bleeding, and continuous ulceration starting from the rectum.
*   **Barium Enema:**
    *   **Loss of haustrations**.
    *   **Lead pipe** or **Hose pipe** appearance: Contracted, smooth, shortened colon in chronic cases.
    *   **Collar button ulcers**: Undermining of mucosa.

---

### 2. Crohn's Disease (Colonic)

**Definition and Pathology**
*   A chronic inflammatory condition that can affect *any* part of the GIT from mouth to anus but has a predilection for the ileocaecal region.
*   **Nature:** **Transmural** inflammation (full thickness).
*   **Distribution:** **Skip lesions** (areas of disease separated by normal bowel).
*   **Macroscopy:**
    *   **Cobblestone appearance**: Deep linear ulcers with intervening oedematous mucosa.
    *   **Fat wrapping** (Creeping fat): Mesenteric fat wraps around the serosal surface.
    *   Thickened mesentery and enlarged lymph nodes.
*   **Microscopy:** **Non-caseating granulomas** (hallmark, though not always found), fissuring ulcers.

**Clinical Features**
*   Abdominal pain, diarrhea (often non-bloody), weight loss, and fever.
*   **Perianal disease:** [[Anal fissure]], anal fistula, and abscesses are common and complex.
*   Palpable mass in the right iliac fossa (if ileocaecal involvement).

**Differences: Ulcerative Colitis vs. Crohn's Disease**

| Feature | Ulcerative Colitis (UC) | Crohn's Disease (CD) |
| :--- | :--- | :--- |
| **Depth** | Mucosa/Submucosa | Transmural (Full thickness) |
| **Distribution** | Continuous, starts at rectum | Skip lesions, anywhere in GIT |
| **Rectal Involvement** | Almost always | Often spared |
| **Granulomas** | No | Yes (Non-caseating) |
| **Fistulas/Strictures** | Rare | Common |
| **Radiology** | Lead pipe appearance | String sign of Kantor |
| **Malignancy Risk** | High | Moderate |

---

### 3. Ischaemic Colitis

**Etiology and Pathology**
*   Caused by transient hypoperfusion of the colon.
*   **Site:** Most commonly affects the **splenic flexure** (watershed area between SMA and IMA territories—Griffiths' point) and the rectosigmoid junction.
*   Associated with atherosclerosis, hypotension, or shock.

**Clinical Features**
*   Sudden onset of crampy left-sided abdominal pain.
*   Followed by the passage of bright red blood or bloody diarrhea.
*   Usually self-limiting but can progress to gangrene or stricture.

**Investigations**
*   **Plain X-ray/Barium Enema:** **Thumbprinting** sign (due to submucosal edema and haemorrhage).
*   **Colonoscopy:** Pale, oedematous mucosa with petechial haemorrhages or ulceration in the watershed areas.

> [!warning] Diagram Alert
> Barium enema showing 'Thumbprinting' indentations along the colonic wall representing submucosal edema

---

### 4. Microscopic Colitis

*   **Definition:** Chronic watery diarrhea with a macroscopically normal appearing colon on endoscopy, but distinct histological changes.
*   **Subtypes:**
    1.  **Lymphocytic Colitis:** Intraepithelial lymphocytosis.
    2.  **Collagenous Colitis:** Thickened subepithelial collagen band.
*   **Association:** Often associated with drugs (NSAIDS, PPIs) or autoimmune conditions (e.g., Coeliac disease).

---

### 5. Other Forms

**Diverticular Colitis**
*   Chronic inflammation in the inter-diverticular mucosa in patients with [[diverticular disease]].
*   Can mimic IBD endoscopically but is limited to the segment containing diverticula.

**Radiation Colitis (Proctitis)**
*   **Aetiology:** Complication of radiotherapy for pelvic malignancies (prostate, cervix, rectum).
*   **Acute phase:** Mucosal edema and hyperemia.
*   **Chronic phase:** Endarteritis obliterans leading to ischaemia, fibrosis, and stricture.
*   **Appearance:** Telangiectasia, pallor, and friability of the mucosa.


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

---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 774
---

# Benign Prostatic Hyperplasia

### Benign Prostatic Hyperplasia (BPH)

Benign prostatic hyperplasia (BPH), also frequently referred to as nodular hyperplasia of prostate (NHP), is a common, non-neoplastic enlargement of the [[prostate gland]]. It is characterized by the hyperplasia of both prostatic stromal cells and [[Simple diffusion|epithelial cells]], resulting in the formation of discrete nodules predominantly in the transitional zone and inner periurethral zone of the prostate. 

#### Pathogenesis and Molecular Mechanisms
The development of BPH is heavily dependent on the action of [[androgens]] and [[estrogens]]. 

*   **Role of DHT:** [[Testosterone]] is converted into [[dihydrotestosterone]] (DHT) by the enzyme 5-alpha-reductase within the prostate. DHT is the most potent androgen and constitutes 90% of the total androgens in the prostate.
*   **Receptor Binding:** DHT binds to nuclear androgen receptors present in both the stromal cells and epithelial cells.
*   **Growth Factor Release:** This hormone-receptor interaction stimulates the release of various growth factors.
*   **Cellular Proliferation:** These growth factors exert *autocrine* and *paracrine* effects, driving continuous cellular division and leading to stromal cell hyperplasia and epithelial cell hyperplasia.
*   **Role of Estrogens:** Age-related increases in circulating [[estrogen]] levels act synergistically by sensitizing the prostatic tissue to the growth-promoting effects of DHT.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of BPH starting from the conversion of testosterone to DHT via 5-alpha-reductase, leading to growth factor release and subsequent stromal and epithelial hyperplasia

#### Gross Morphology
*   **Size and Weight:** The enlarged prostate is nodular, smooth, and firm, often weighing between 40 to 80 grams, which is 2 to 4 times its normal weight.
*   **Location:** The hyperplastic nodules arise primarily in the inner periurethral prostatic gland, causing significant compression of the prostatic urethra. 
*   **False Capsule Formation:** The expanding central nodules compress the surrounding normal peripheral prostatic tissue, forming a false capsule that allows surgeons to easily enucleate the nodular masses.
*   **Cut Surface Appearance:**
    *   *Primarily Glandular BPH:* Appears yellow-pink, soft, honey-combed, and typically exudes a milky fluid.
    *   *Primarily Fibromuscular BPH:* Appears firm, pale, and homogeneous, and does not exude milky fluid.

#### Microscopic Features
Microscopically, BPH exhibits hyperplasia of all three tissue elements: glandular, fibrous, and muscular, albeit in varying proportions.

*   **Glandular Hyperplasia:** The hyperplastic glands exhibit exaggerated intra-acinar papillary infoldings supported by delicate fibrovascular cores. 
*   **Two-Cell Layer:** A hallmark confirming the benign nature of the lesion is that the glands are lined by two distinct layers: an inner layer of tall columnar mucus-secreting cells and an outer layer of cuboidal cells or flattened basal cells. The basement membrane remains intact.
*   **Stromal Hyperplasia:** There is prominent fibrous proliferation and muscular proliferation between the glands.
*   **Secondary Changes:** Foci of squamous metaplasia and small areas of [[infarction]] are frequently observed within the hyperplastic nodules.

#### Clinical Features and Complications
Symptoms arise predominantly because the central location of the nodules compresses the prostatic urethra. 
*   **Lower Urinary Tract Symptoms (LUTS):** Patients commonly present with hesitancy, poor urinary stream, terminal dribbling, increased frequency, and nocturia.
*   **Secondary Bladder Changes:** Chronic obstruction leads to [[hypertrophy]] of the bladder wall smooth muscle and increases the risk of developing bladder diverticula.
*   **Other Findings:** Patients may experience microscopic hematuria. Prostate-specific antigen (PSA) may be mildly elevated (usually < 10 ng/mL) due to the increased mass of glandular tissue, which must be differentiated from carcinoma.

#### Medical Management Principles
*   **Alpha-1 Antagonists:** Drugs such as terazosin are used to relax the smooth muscle of the bladder neck and prostate to relieve symptoms.
*   **5-Alpha-Reductase Inhibitors:** Drugs such as [[5-Alpha Reductase Inhibitors|finasteride]] block the conversion of testosterone to DHT, reducing prostate volume over time.

#### Differentiating BPH from Prostatic Carcinoma

| Feature | Benign Prostatic Hyperplasia | Prostatic Carcinoma |
| :--- | :--- | :--- |
| **Zone of Origin** | Transitional zone / Inner periurethral zone | Peripheral glands / Posterior lobe |
| **Urethral Compression** | Early and prominent | Rare or occurs very late in the disease |
| **Glandular Lining** | Double layer (Inner columnar + Outer basal cells) | Single layer of malignant cells (Basal cell layer is lost) |

#### Easy-to-Remember Mnemonic
**"BPH PULLS"**
*   **B** - **B**asal cell layer remains intact (2 layers total)
*   **P** - **P**eriurethral / transitional zone origin
*   **H** - **H**yperplasia of both stroma and glands
*   **P** - **P**SA mildly elevated (< 10 ng/mL)
*   **U** - **U**rethral compression occurs early
*   **L** - **L**ower urinary tract symptoms (hesitancy, dribbling)
*   **L** - **L**eaves peripheral zone alone (unlike cancer)
*   **S** - **S**mooth, firm, and enlarged on digital rectal exam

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

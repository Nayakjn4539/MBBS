---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 258
---
# Mononuclear inflammation

### Mononuclear Inflammation in Infectious Diseases

**Definition and Core Components**
Mononuclear inflammation is a distinctive pattern of tissue reaction to specific infectious agents, typically characterizing chronic inflammation but also manifesting acutely in certain infections. The inflammatory infiltrate is predominantly composed of the following mononuclear cells:
*   **[[Lymphocytes]]** (B cells and T cells)
*   **Plasma cells**
*   **[[Macrophages]]** (and their specialized derivatives).

Unlike acute suppurative inflammation which is dominated by [[Leukocyte Classification#Neutrophils|neutrophils]], mononuclear infiltrates are typically evoked by viruses, intracellular bacteria, spirochetes, and certain parasites.

---

### Pathological Patterns in Specific Infections

#### 1. Viral Infections
Viral pathogens frequently elicit an interstitial and perivascular mononuclear inflammatory reaction rather than a purulent exudate.
*   **[[Mumps]]**: In mumps parotitis, the gland interstitium becomes edematous and is diffusely infiltrated by macrophages, lymphocytes, and plasma cells, which compress the acini and ducts. In mumps encephalitis, there is characteristic perivenous demyelination and perivascular mononuclear cuffing.
*   **[[Measles]]**: The classic blotchy rash is produced by dilated skin vessels accompanied by a mononuclear perivascular infiltrate. In the lungs, it causes peribronchial and interstitial mononuclear cell infiltration.
*   **Viral Encephalitis**: Viral infection of the brain parenchyma classically shows perivascular and parenchymal mononuclear cell infiltrates, accompanied by single-cell necrosis and neuronophagia.

#### 2. Spirochaetal Infections
*   **[[Syphilis]]**: Infection by [[Treponema pallidum]] elicits a hallmark mononuclear inflammatory infiltrate that is exceptionally rich in plasma cells and lymphocytes.
*   **Obliterative endarteritis**: A characteristic obstructive vascular lesion seen in syphilis, where the mononuclear infiltrates surround small arteries and arterioles (periarteritis) causing progressive luminal narrowing.

#### 3. Rickettsial Infections
*   **Typhus Fever and [[Rocky Mountain spotted fever]]**: Characterized by small vessel lesions. A distinct cuff of mononuclear inflammatory cells surrounds the affected capillaries, arterioles, and venules, often leading to endothelial swelling and vascular thrombosis.

#### 4. Parasitic Infections
*   **[[African Trypanosomiasis]]**: Caused by [[Trypanosoma brucei]], the initial bite site develops a large, red, rubbery chancre containing numerous parasites surrounded by a dense, predominantly mononuclear inflammatory infiltrate. Chronic stages show lymph nodes and spleen enlarged due to massive infiltration by lymphocytes, plasma cells, and macrophages.
*   **[[Visceral Leishmaniasis]] (Kala-azar)**: Invades the [[mononuclear phagocyte system]], leading to heavy parasitization of macrophages throughout the spleen, liver, and bone marrow, accompanied by an increased number of plasma cells.

> [!warning] Diagram Alert
> Microscopic illustration of a perivascular mononuclear cuffing in brain tissue, showing lymphocytes and macrophages surrounding a cerebral blood vessel

---

### Granulomatous Inflammation: A Specialized Mononuclear Response

**Definition**
[[Granulomatous inflammation]] is a distinct pattern of chronic mononuclear inflammation triggered by microbes that resist elimination. It serves to wall off the offending agent when eradication fails.

**Microscopic Features**
*   **Epithelioid cells**: Activated macrophages develop a pink, granular cytoplasm with indistinct cell boundaries, morphologically resembling epithelial cells.
*   **Multinucleated giant cells**: Fusion of multiple activated macrophages forms giant cells (40 to 50 µm in diameter), such as Langhans giant cells (nuclei arranged in a horseshoe pattern) or foreign body giant cells.
*   **Peripheral Cuff**: The granuloma is characteristically encircled by a collar of lymphocytes and plasma cells, and in older lesions, a rim of [[Scleroderma|fibroblasts]].

**Classic Examples of Infectious Granulomas**

| Disease | Etiologic Agent | Characteristic Pathological Features |
| :--- | :--- | :--- |
| **[[Tuberculosis]]** | *[[Mycobacterium tuberculosis]]* | Caseating granulomas (tubercles) with central caseation necrosis; Langhans giant cells; presence of acid-fast bacilli. |
| **[[Leprosy]]** (Tuberculoid) | *[[Mycobacterium leprae]]* | Non-caseating epithelioid cell granulomas; organisms are sparse or absent. |
| **Syphilis** (Tertiary) | *Treponema pallidum* | Syphilitic gummas with central coagulative necrosis, surrounded by palisading macrophages, fibroblasts, and a dense plasma cell infiltrate. |
| **Fungal Infections** | *[[Cryptococcus neoformans]]*, *[[Histoplasmosis\|Histoplasma]]* | Chronic granulomatous reaction composed of macrophages, lymphocytes, and foreign body-type giant cells; organisms often visible within or around macrophages. |

> **Mnemonic for cells involved in typical mononuclear infiltrates:**
> **LPM** = **L**ymphocytes, **P**lasma cells, **M**acrophages.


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

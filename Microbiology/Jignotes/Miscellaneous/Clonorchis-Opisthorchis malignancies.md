---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 637
---

# Clonorchis-Opisthorchis malignancies

### Overview of Hepatic Trematodes and Associated Malignancies

[[Clonorchis sinensis]] (commonly known as the Chinese liver fluke or Oriental liver fluke) and Opisthorchis species (including Opisthorchis felineus and Opisthorchis viverrini) are hepatic trematodes that chronically parasitize the human biliary system. Chronic infection with these liver flukes is uniquely associated with the development of malignancy in the liver, specifically [[cholangiocarcinoma]].

### The Causative Agents

The primary parasites implicated in this oncogenic process include:
*   **Clonorchis sinensis**: Found predominantly in Asian countries.
*   **Opisthorchis viverrini**: The Southeast Asian liver fluke.
*   **Opisthorchis felineus**: The cat liver fluke, found in Central/Eastern Europe and Russia. 

*All of these organisms reside within the bile duct of the definitive human host*.

### Pathogenesis of Cholangiocarcinoma

The development of bile duct carcinoma (cholangiocarcinoma) is a step-wise process driven by chronic infection and a heavy worm burden. The pathogenesis involves both mechanical and chemical damage to the biliary system:

1.  **Obstruction and Irritation**: Adult flukes residing in the bile duct cause mechanical obstruction and release irritating parasitic toxins.
2.  **Inflammation and Retention**: This irritation leads to cholangitis (inflammation of the bile ducts), dilatation of the biliary tract, and significant bile retention.
3.  **Cellular Changes**: The constant inflammatory state triggers marked ductal epithelial hyperplasia, periductal inflammation, and progressive [[fibrosis]].
4.  **Pre-malignant Transformation**: The hyperplastic epithelium undergoes further changes, presenting as adenomatous hyperplasia of the ductal epithelium. 
5.  **Malignancy**: Prolonged chronic irritation over many years eventually transforms these lesions into frankly malignant cholangiocarcinoma.

> [!warning] Diagram Alert
> Flowchart illustrating the step-wise progression from biliary obstruction by Clonorchis/Opisthorchis adult flukes to chronic cholangitis, ductal epithelial hyperplasia, adenomatous hyperplasia, and ultimate transformation into cholangiocarcinoma

### Risk Factors for Malignant Transformation

While the infection itself is the primary trigger, certain host factors significantly increase the risk of developing cholangiocarcinoma secondary to these trematodes:
*   **Advanced Age**: Most commonly seen in elderly patients, specifically in the 60–80 years age group.
*   **Underlying Biliary Disease**: Patients with pre-existing [[primary sclerosing cholangitis]] are at a much higher risk for malignant transformation.

### Summary of Organisms and Malignancy

| Parasite | Common Name | Anatomical Habitat | Associated Malignancy |
| :--- | :--- | :--- | :--- |
| **Clonorchis sinensis** | Chinese liver fluke | Bile duct | Cholangiocarcinoma |
| **Opisthorchis viverrini** | Southeast Asian liver fluke | Bile duct | Cholangiocarcinoma |
| **Opisthorchis felineus** | Cat liver fluke | Bile duct | Cholangiocarcinoma |

*(Note: In addition to malignancy, chronic infection can also cause hepatitis and cholangitis).*

> **Mnemonic:** 
> To easily remember the liver flukes that cause biliary cancer, think of the acronym **C.O.C.**!
> **C**lonorchis & **O**pisthorchis cause **C**holangiocarcinoma.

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

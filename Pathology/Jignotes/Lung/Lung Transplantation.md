---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 543
---

# Lung Transplantation

Specific information regarding lung transplantation is not available in the provided sources. However, the general principles of transplant pathology, including graft rejection mechanisms that apply to solid organ transplants, are detailed in the source material. 

**Types of Transplants**
*   **Autograft:** Tissue transplanted from one site to another within the same body, which carries no risk of rejection.
*   **Isograft (Syngeneic):** Transplantation between identical twins.
*   **Allograft:** Transplantation between different individuals of the same species.
*   **Xenograft:** Transplantation between different species.

**Prerequisites for Transplantation**
Successful transplantation generally requires careful matching to minimize the risk of rejection. This primarily involves ABO blood group matching and Human Leukocyte Antigen (HLA) matching. The major histocompatibility complex (MHC) or HLA genes are located on the short arm of chromosome 6.

**Mechanisms of Graft Rejection**
When an immunocompetent host receives a donor organ, the host's immune cells may attack the graft. Rejection is categorized into three main temporal and mechanistic patterns:
1. **Hyperacute Rejection:** This occurs immediately, typically within 48 hours or even while the patient is still on the operating table. It is a Type II hypersensitivity reaction driven by preformed antibodies in the recipient, which can arise from previous blood transfusions, prior transplantations, pregnancies, or ABO blood group incompatibility. Pathologically, it manifests with fibrinoid necrosis, microthrombi in vessels, and rapid occlusion of the graft vasculature.
2. **Acute Rejection:** This form develops days to months after the transplant. It can be cell-mediated (a Type IV hypersensitivity reaction involving T-cells that cause tubulitis and endotheliitis) or humoral (a Type II hypersensitivity reaction where newly synthesized antibodies cause leukocyte infiltration of the graft vessels).
3. **Chronic Rejection:** Developing over months to years, this cell-mediated rejection is characterized by progressive organ dysfunction. The hallmark morphological changes include dense intimal fibrosis and thickening of the graft arterioles, leading to ischemic injury of the graft parenchyma. The cellular infiltrate is typically mononuclear and features numerous plasma cells and eosinophils.

**Graft-Versus-Host Disease (GVHD)**
In contrast to standard graft rejection, GVHD occurs primarily in immunocompromised hosts (such as those receiving stem cell or bone marrow transplants) when immunocompetent donor cells attack the host's tissues. The organs most frequently affected by GVHD are the skin, gastrointestinal tract, and liver.

*(Note: Because specific details regarding lung-specific transplant pathology, complications, and indications are not covered in the provided sources, you may want to independently consult external medical literature to explore those aspects of lung transplantation.)*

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

---
status: pending
tags: []
subject: Obstetrics
topic: Special Topics In Obstetrics
up: 295
---

# Immunology in Obstetrics

### **The Immunological Paradox of Pregnancy**
*   The [[Human Chorionic Gonadotropin|fetus]] acts as a **fetal allograft**, receiving half of its [[histocompatibility antigens]] from the father.
*   Despite this antigenic incompatibility between the fetus and the mother, the fetus is repeatedly tolerated and not rejected by the maternal immune system.
*   This phenomenon makes successful pregnancy an **immunological paradox**.
*   While the exact mysterious mechanisms preventing rejection are complex, research has shown that pregnancy may not necessarily require an intact maternal immune system. Viable births have been documented in women with severe immune deficiencies and agammaglobulinemia.

### **Immunogenicity of the Trophoblasts**
The survival of the fetal semiallograft was originally hypothesized by Sir Peter Medawar to be due to **immunological neutrality**, suggesting the placenta was immunologically inert. Current understanding relies on the altered expression of major histocompatibility complex (MHC) antigens or human leukocyte antigens (HLA):
*   **Villous trophoblasts**: These cells completely lack both MHC class I antigens and MHC class II antigens. Because of this absence, they remain immunologically inert at all gestational stages and do not elicit a maternal immune response.
*   **Invasive extravillous cytotrophoblasts**: Unlike villous trophoblasts, these cells *do* express specific MHC class I molecules (such as HLA-G). These specialized molecules interact with the maternal immune cells (like decidual natural killer cells) to foster tolerance rather than rejection.

### **Alloimmunity and Recurrent Pregnancy Loss**
Some obstetrical complications, particularly early pregnancy loss, possess an underlying immunological etiology. **Alloimmunity** is a known factor contributing to [[recurrent miscarriage]]. 
*   **Pathogenesis**: The core issue is the failure of maternal recognition of the **trophoblast lymphocyte cross-reactive antigen (TLX)**.
*   **Mechanism**: This lack of recognition leads to an absence of production of protective **blocking antibodies** by the mother. 
*   **Etiology**: It is primarily caused by an excessive sharing of Human Leucocyte Antigen (HLA) between the reproductive partners.
*   **Clinical Guideline**: Routine parenteral HLA typing of the partners is currently **not recommended**.

### **Immunostimulating Therapies: Leukocyte Immunization**
Historically, theories suggested that either an inappropriately weak or an unusually strong immune response to tissue-specific differentiation antigens could cause pregnancy failure. This led to the experimental use of leukocyte immunization.
*   **Procedure**: The maternal immune system is stimulated using alloantigens derived from either paternal leukocytes or pooled donor leukocytes.
*   **Efficacy**: Large, prospective, randomized, double-blinded placebo-controlled trials (such as the *REMIS study*) and subsequent meta-analyses have demonstrated **no efficacy** for paternal leukocyte immunization in treating unexplained recurrent pregnancy loss.
*   **Complications and Risks**: This therapy poses significant risks to both the mother and the fetus. Reported adverse outcomes include:
    *   [[Hematopoetic Stem cell Transplantation|Graft-versus-host disease]]
    *   Severe **intrauterine growth restriction (IUGR)**
    *   Fatal fetal **[[Drug Induced Thrombocytopenia|thrombocytopenia]]** (due to maternal alloimmunization against platelets present in the paternal leukocyte preparation)
    *   Various autoimmune and isoimmune complications
*   **Current Recommendation**: The routine use of leukocyte immunization for recurrent abortion cannot be clinically justified. It should only be conducted under strict, informed consent within appropriately controlled experimental trials.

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

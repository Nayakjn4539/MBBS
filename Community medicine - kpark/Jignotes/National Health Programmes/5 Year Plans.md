---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.3
Date: 2026-03-25
Time: 00:15
video link:
---
Here is the detailed tabular breakdown of all the Five-Year Plans for India mentioned in the provided text, outlining their respective timelines, growth targets, actual achievements, key goals, and the changes or outcomes they brought about.

| Name              | Year      | Targets (Growth) | Targets Achieved (Actual Growth)   | Key Goals                                                                                                                                                                                                       | Changes Made by the Plans / Outcomes                                                                                                                                                                                                                            |
| :---------------- | :-------- | :--------------- | :--------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **First Plan**    | 1951-1956 | 2.1%             | 3.6%                               | Focused on agriculture, price stability, power, and transport to combat severe food shortages and mounting inflation.                                                                                           | Proved to be a successful plan primarily due to good harvests in the final two years; the objectives of refugee rehabilitation, price control, and food self-sufficiency were largely achieved.                                                                 |
| **Second Plan**   | 1956-1961 | 4.5%             | 4.3%                               | Conceived in an atmosphere of economic stability, it focused on rapid industrialization, specifically heavy and basic industries, based on the Mahalanobis Model.                                               | The plan was only moderately successful; an acute shortage of foreign exchange led to the pruning of development targets, and a price rise of about 30% was observed.                                                                                           |
| **Third Plan**    | 1961-1966 | 5.6%             | 2.8%                               | Aimed to make India a "self-reliant" and "self-generating" economy by giving top priority to agriculture to support exports and industry.                                                                       | The plan was a thorough failure in reaching its targets due to unforeseen conflicts (Chinese aggression in 1962, Indo-Pak war in 1965) and a severe drought; the approach ultimately shifted from development to "defence & development".                       |
| **Fourth Plan**   | 1969-1974 | 5.7%             | 3.3%                               | Aimed at "growth with stability" and "progressive achievement of self-reliance," with a main emphasis on the growth rate of agriculture to propel other sectors.                                                | Considered a big failure; while the first two years saw record production, the last three suffered from poor monsoons, deteriorating inflation, and the influx of Bangladeshi refugees.                                                                         |
| **Fifth Plan**    | 1974-1979 | 4.4%             | 4.8%                               | Proposed two main objectives: "removal of poverty" (Garibi Hatao) and "attainment of self-reliance" through better income distribution and a higher domestic savings rate.                                      | Due to high inflation fueled by oil price hikes, cost calculations proved completely wrong, forcing upward revisions of public sector outlays; the plan was terminated early in 1978 when the Janta Party came to power.                                        |
| **Sixth Plan**    | 1980-1985 | 5.2%             | 5.7%                               | Focused on increasing national income, modernizing technology, and decreasing poverty/unemployment through skill transfer schemes (TRYSEM, IRDP) and population control.                                        | Broadly taken as a success as most targets were realized, even though the final year faced severe famine conditions and a drop in agricultural output.                                                                                                          |
| **Seventh Plan**  | 1985-1990 | 5.0%             | 6.0%                               | Aimed at accelerating food grain production, increasing employment opportunities, and raising productivity with a core focus on "food, work & productivity".                                                    | Very successful; the economy recorded a 6% growth rate, successfully pulling the decade of the 80s out of the struggling "Hindu Rate of Growth".                                                                                                                |
| **Eighth Plan**   | 1992-1997 | 5.6%             | 6.8%                               | Undertook drastic policy measures to combat widening budget deficits and recession through the introduction of fiscal and economic reforms, including liberalization.                                           | Resulted in rapid economic growth (the highest annual growth rate up to that point), high growth in agriculture and manufacturing, and improvements in trade and the current account deficit.                                                                   |
| **Ninth Plan**    | 1997-2002 | 6.5%             | 5.4%                               | Focused on "Growth With Social Justice & Equality," depending predominantly on the private sector (including FDI) and assigning priority to agriculture and rural development to eradicate poverty.             | The State's role shifted to increasingly act as a facilitator, involving itself more heavily in the social sector (education, health) and infrastructure where private participation was limited.                                                               |
| **Tenth Plan**    | 2002-2007 | 8.0%             | 7.6%                               | Declared agriculture as the prime moving force of the economy; set specific "monitorable targets" for 11 key indicators like reducing infant/maternal mortality, gender gaps, and cleaning polluted rivers.     | Governance was recognized as a vital factor of development; the role of States in planning increased, with greater involvement of Panchayati Raj Institutions to achieve balanced regional development.                                                         |
| **Eleventh Plan** | 2007-2012 | 9.0%             | 8.0%                               | Aimed "Towards Faster & More Inclusive Growth"; focused on rapid growth, reducing poverty/unemployment, environmental sustainability, and ensuring electricity and broadband connectivity to villages.          | Poverty declined at twice the rate of previous periods; while the plan started with a 9.3% growth rate, it decelerated due to global financial crises (2008 and 2011), making the 8% average achievement satisfactory.                                          |
| **Twelfth Plan**  | 2012-2017 | 8.0%             | _(Faced early deceleration to 5%)_ | Aimed at "Faster, Sustainable, and More Inclusive Growth"; focused on bringing the economy back to rapid growth while prioritizing environmental sustainability, human capital development, and infrastructure. | Operated during a global economic slowdown and faced domestic macro-economic imbalances/inflation; changes included tackling implementation constraints in large infrastructure projects and tax-related reforms like GST to revive private/public investments. |

> [!Note] _Note: The continuous five-year planning cycle was briefly interrupted a few times due to economic and political challenges, resulting in "Plan Holidays" with Three Annual Plans from 1966-1969, a "Rolling Plan" from 1978-1980, and two Annual Plans in 1990-1992._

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

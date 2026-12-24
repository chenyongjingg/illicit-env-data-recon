# -*- coding: utf-8 -*-
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch

BATCH = {
 "regulator": [
  ("mee_2022_carbon_4inst", "https://www.mee.gov.cn/ywgz/ydqhbh/wsqtkz/202203/t20220314_971398.shtml", False),
  ("mee_2024_batch18", "https://www.mee.gov.cn/ywgz/sthjzf/zfzdyxzcf/202408/t20240808_1083614.shtml", False),
  ("mee_2022_batch4", "https://www.mee.gov.cn/ywdt/xwfb/202206/t20220609_985021.shtml", False),
  ("mee_2025_presser", "https://www.mee.gov.cn/ywdt/xwfb/202503/t20250326_1104787.shtml", False),
  ("gd_2026_batch3", "https://gdee.gd.gov.cn/gkmlpt/content/4/4974/post_4974981.html", False),
  ("hefei_carbon_penalty", "https://sthjj.hefei.gov.cn/public/5851/112788014.html", False),
  ("pds_carbon_penalty", "https://sthjj.pds.gov.cn/contents/11283/459561.html", False),
  ("lvliang_carbon_penalty", "http://www.lvliang.gov.cn/llxxgk/zfxxgk/xxgkml/gbmwj/hbj/fdzdgknr_55371/hjbhly_55382/xzcfxzqz_55384/202611/t20261120_2076366.html", False),
  ("hubei_tenglong_penalty", "http://sthjt.hubei.gov.cn/fbjd/zc/zcwj/sthjt/ehfa/202612/t20261215_6147088.shtml", False),
  ("huangshi_2026_batch7", "http://sthjj.huangshi.gov.cn/zwgk/fdzdgk/wsgs/202612/t20261223_1384243.html", False),
 ],
 "court": [
  ("spp_jiading_202610", "https://www.spp.gov.cn/spp/zdgz/202610/t20261019_738864.shtml", False),
  ("jcrb_meiyan_202610", "https://www.jcrb.com/fw/jszb/zx/202610/t20261022_1037234.html", False),
  ("yueyang_xie_2025", "http://yylqfy.hunancourt.gov.cn/article/detail/2025/04/id/8784364.shtml", False),
  ("wugang_henan_2023", "https://hnwgfy.hncourt.gov.cn/public/detail.php?id=2976", False),
  ("hebei_dacheng_2025", "https://lfdcxfy.hebeicourt.gov.cn/article/detail/2025/10/id/9034745.shtml", False),
  ("shaanxi_railway_case", "https://sthjt.shaanxi.gov.cn/ztzl/dlb/dxal/202503/t20250320_3464406.html", False),
  ("spc_2024_env_cases", "https://www.court.gov.cn/zixun/xiangqing/457751.html", False),
  ("shaanxi_gov_typical", "https://www.shaanxi.gov.cn/xw/sxyw/202506/t20250609_3529220_wap.html", False),
  ("gmw_hunan_vehicle_2025", "https://legal.gmw.cn/2025-07/16/content_38157025.htm", False),
  ("jcrb_pudong_114", "http://www.jcrb.com/procuratorate/jckx/202601/t20260115_7533121.html", False),
  ("gmw_pudong_114", "https://m.gmw.cn/2026-01/15/content_1304304460.htm", False),
  ("shfzb_pudong_114", "http://www.shfzb.com.cn/shfzb/html/2026-01/13/content_150410_3035943.htm", False),
  ("jsjc_cheliang_202610", "https://www.jsjc.gov.cn/shzs/fzzc/202610/t20261012_1364235.shtml", False),
  ("gmw_zhang_mq_2025", "https://m.gmw.cn/2025-06/16/content_1304060941.htm", False),
  ("xinzhou_cheliang_2025", "https://xzxffy.shanxify.gov.cn/article/detail/2025/02/id/8702766.shtml", False),
  ("sh_first_case_acef", "http://www.acef-water.com.cn/display.php?id=1676", False),
  ("sh_szfy_rmrb", "http://www.shszfy.gov.cn/detail.jhtml?id=2025051909080634709dba8e6603e94a", False),
 ],
 "security": [
  ("xinhua_20260113_cehui", "http://xinhuanet.com/politics/20260113/5fe35636f177440eb90777c23e71e0c8/c.html", False),
  ("gdzf_202410_cehui", "https://www.gdzf.org.cn/index/shjj/content/post_170564.html", False),
  ("gmw_shaxx_map_15yr", "https://m.gmw.cn/2025-11/11/content_1304220793.htm", False),
  ("thepaper_shaxx_map", "https://www.thepaper.cn/newsdetail_forward_31938892", False),
  ("china_20250909_cehui", "http://big5.china.com.cn/gate/big5/news.china.com.cn/2025-09/09/content_118068136.shtml", False),
  ("ifeng_weather_202605", "https://news.ifeng.com/c/8tUGtiVHYRd", True),
  ("cpd_weather_202605", "https://news.cpd.com.cn/n3569/526/t_1234960.html", False),
  ("gszfw_data_2025", "https://www.gszfw.gov.cn/Wap/Show/459400", False),
  ("cnr_weather_20260129", "http://military.cnr.cn/nrjx/20260129/t20260129_527510097.shtml", False),
 ],
 "ecommerce": [
  ("xinkb_furniture_20260825", "https://www.163.com/dy/article/L55TVE2C05509IQZ.html", False),
  ("bjnews_epaper_20260826", "https://epaper.bjnews.com.cn/html/2026/20260826/20260826_A12/20260826_A12_01_3500_2092279738499338242.html", False),
  ("instrument_cctv_20260908", "https://www.instrument.com.cn/news/20260908/972736.shtml", False),
  ("china_formaldehyde_cert_600", "https://news.china.com/socialgd/10000169/20250722/48640282.html", False),
  ("toutiao_jl1_price", "https://www.toutiao.com/article/7702349255431701032/", False),
  ("mapsinfo_price_2026", "https://www.mapsinfo.net/article/satellite-imagery-price-2026/", False),
 ],
 "intl": [
  ("ftc_kochava_202605", "https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-ban-kochava-subsidiary-selling-sensitive-location-data-settle-charges-they-sold-location-data", True),
  ("dwcon_202607_report", "https://www.dwcon.cn/post/4983", False),
  ("zerozone_daily", "https://0.zone/dailyDetails/JLbCMJsBp1ppm_bb0pXQ", False),
  ("telemetr_iran_shapefile", "https://telemetr.io/ch/channels/1646286649-iran_shapefile", True),
  ("telemetr_gishusam", "https://telemetr.io/ch/channels/1336474046-gishusam", True),
  ("arxiv_2609_16232", "https://export.arxiv.org/pdf/2609.16232", True),
  ("acsac2025_broker", "https://www.acsac.org/2025/files/web/acsac2025-75-willocx.pdf", True),
  ("tandf_capability_2024", "https://www.tandfonline.com/doi/full/10.1080/02684527.2024.2437955", True),
  ("telegram_iran_shapefile", "https://t.me/s/iran_shapefile", True),
  ("telegram_gishusam", "https://t.me/s/gishusam", True),
 ],
}

if __name__ == "__main__":
    which = sys.argv[1:] or list(BATCH)
    for src in which:
        for tag, url, proxy in BATCH[src]:
            r = fetch(url, src, tag, proxy=proxy, timeout=30)
            m = r["meta"]
            print("%-28s %-4s %8d  %s  %s" % (tag, m["status"], m["bytes"], "PX" if proxy else "--", m["error"][:60]))
            time.sleep(0.4)

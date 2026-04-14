import pandas as pd
import numpy as np
import os
import sys

script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

from src.analyzer import load_social_data, perform_comprehensive_analysis
from src.visualizer import generate_all_social_charts

def generate_report(analysis_results, output_file='output/social_network_report.txt'):
    os.makedirs('output', exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("Social Network Analysis Report\n")
        f.write("=" * 60 + "\n\n")
        
        f.write("CATEGORY PERFORMANCE\n")
        f.write("-" * 40 + "\n")
        cat_perf = analysis_results['category_performance']
        for idx, row in cat_perf.iterrows():
            f.write(f"\n{idx}:\n")
            f.write(f"  Avg Followers: {row['avg_followers']:.0f}\n")
            f.write(f"  Avg Engagement: {row['avg_engagement']:.4f}\n")
            f.write(f"  Avg Influence: {row['avg_influence']:.2f}\n")
        
        f.write("\n\nVERIFIED USERS ANALYSIS\n")
        f.write("-" * 40 + "\n")
        verified = analysis_results['verified_analysis']
        f.write(f"Verified Users: {verified['verified']['count']}\n")
        f.write(f"  Avg Followers: {verified['verified']['avg_followers']:.0f}\n")
        f.write(f"  Avg Engagement: {verified['verified']['avg_engagement']:.4f}\n")
        f.write(f"\nUnverified Users: {verified['unverified']['count']}\n")
        f.write(f"  Avg Followers: {verified['unverified']['avg_followers']:.0f}\n")
        f.write(f"  Avg Engagement: {verified['unverified']['avg_engagement']:.4f}\n")
        
        f.write("\n\nINFLUENCE TIERS\n")
        f.write("-" * 40 + "\n")
        tiers = analysis_results['influence_tiers']
        for tier, count in tiers.items():
            f.write(f"  {tier}: {count}\n")
        
        f.write("\n\nTOP INFLUENCERS\n")
        f.write("-" * 40 + "\n")
        top_inf = analysis_results['influencers']['top_10']
        for user in top_inf[:5]:
            f.write(f"  {user['username']}: {user['influence_score']:.2f} ({user['category']})\n")
        
        f.write("\n\nVIRALITY ANALYSIS\n")
        f.write("-" * 40 + "\n")
        virality = analysis_results['virality']
        f.write(f"Average Virality Score: {virality['avg_virality']:.2f}\n")
        f.write(f"Viral Threshold (90th percentile): {virality['viral_threshold']:.2f}\n")
    
    print(f"Report saved to {output_file}")

def main():
    print("Social Network Analysis System v1.0")
    print("=" * 40)
    
    os.makedirs('output', exist_ok=True)
    
    df = load_social_data('data/social_network.csv')
    print(f"Loaded {len(df)} user records")
    print(f"Categories: {df['category'].unique().tolist()}")
    print(f"Verified users: {df['verified'].sum()}")
    
    print("\nPerforming analysis...")
    results = perform_comprehensive_analysis(df)
    
    print("\nCategory Performance:")
    for idx, row in results['category_performance'].iterrows():
        print(f"  {idx}: {row['avg_followers']:.0f} followers, {row['avg_engagement']:.4f} engagement")
    
    print("\nInfluence Tiers:")
    for tier, count in results['influence_tiers'].items():
        print(f"  {tier}: {count}")
    
    print("\nGenerating charts...")
    generate_all_social_charts(results)
    
    print("\nGenerating report...")
    generate_report(results)
    
    print("\nAnalysis complete!")
    print("Output files saved to 'output/' directory")

if __name__ == '__main__':
    main()

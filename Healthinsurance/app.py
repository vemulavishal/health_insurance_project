def main():
    from Healthinsurance import create_app
    app = create_app()
    app.run(debug=True)
if __name__ == '__main__':
    main()


